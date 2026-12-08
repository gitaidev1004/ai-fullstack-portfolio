package com.aifullstack.backend.service;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aifullstack.backend.entity.TrafficAlert;
import com.aifullstack.backend.entity.TrafficData;
import com.aifullstack.backend.repository.TrafficAlertRepository;
import com.aifullstack.backend.repository.TrafficDataRepository;
import com.aifullstack.backend.repository.TrafficSpotRepository;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;

@Slf4j
@Service
@RequiredArgsConstructor
public class TrafficService {

    /** 평균 대비 이 비율 아래로 떨어지면 이상으로 본다 */
    private static final double SLOWDOWN_RATIO = 0.6;
    private static final int CONGESTION_SPEED = 20;

    private final TrafficDataRepository dataRepository;
    private final TrafficSpotRepository spotRepository;
    private final TrafficAlertRepository alertRepository;

    /** 관측값을 저장하고 이상 여부를 판단한다 */
    @Transactional
    public Map<String, Object> collect(Long spotId, int speed,
                                       int vehicles) {

        TrafficData data = TrafficData.builder()
                .spotId(spotId)
                .speed(speed)
                .vehicles(vehicles)
                .measuredAt(LocalDateTime.now())
                .build();
        dataRepository.save(data);

        // 최근 30분 평균과 비교한다
        LocalDateTime from = LocalDateTime.now().minusMinutes(30);
        Double average = dataRepository.averageSpeed(spotId, from);

        String alertType = null;
        String message = null;

        if (speed <= CONGESTION_SPEED) {
            alertType = "CONGESTION";
            message = String.format("정체 발생 — 현재 속도 %dkm/h", speed);

        } else if (average != null && average > 0
                && speed < average * SLOWDOWN_RATIO) {
            alertType = "SLOWDOWN";
            message = String.format(
                    "속도 급감 — 평균 %.0fkm/h 대비 %dkm/h",
                    average, speed);
        }

        if (alertType != null) {
            alertRepository.save(TrafficAlert.builder()
                    .spotId(spotId)
                    .alertType(alertType)
                    .message(message)
                    .beforeSpeed(average == null ? 0 : average.intValue())
                    .afterSpeed(speed)
                    .build());
            log.warn("지점 {} {} : {}", spotId, alertType, message);
        }

        return Map.of("spotId", spotId, "speed", speed,
                      "average", average == null ? 0 : Math.round(average),
                      "alert", alertType == null ? "NONE" : alertType);
    }

    /** 화면에 표시할 현황 요약 */
    @Transactional(readOnly = true)
    public Map<String, Object> dashboard() {
        LocalDateTime from = LocalDateTime.now().minusMinutes(10);

        List<Object[]> latest = dataRepository.latestPerSpot(from);
        long congested = latest.stream()
                .filter(row -> ((Number) row[2]).intValue()
                        <= CONGESTION_SPEED)
                .count();

        double avgSpeed = latest.stream()
                .mapToInt(row -> ((Number) row[2]).intValue())
                .average().orElse(0);

        return Map.of(
                "spotCount", spotRepository.count(),
                "activeSpots", latest.size(),
                "avgSpeed", Math.round(avgSpeed),
                "congestedCount", congested,
                "todayCount", dataRepository.countToday(),
                "alerts", alertRepository.findTop10ByOrderByCreatedAtDesc());
    }
}
