package com.aifullstack.backend.util;

import java.util.List;
import java.util.Map;

/** Java 21 문법 요약 (학습용 예제) */
public class JavaFeatureDemo {

    /** 1) 텍스트 블록 — 여러 줄 문자열을 그대로 적는다 */
    public static String sampleQuery() {
        return """
               SELECT p.id, p.title, u.username
                 FROM project p
                 JOIN users u ON u.id = p.owner_id
                WHERE p.status = 'DOING'
                ORDER BY p.created_at DESC
               """;
    }

    /** 2) var — 타입을 컴파일러가 추론한다 (지역 변수에서만) */
    public static void localVar() {
        var names = List.of("챗봇", "번역기", "요약기");
        var counts = Map.of("todo", 3, "doing", 2, "done", 7);

        for (var name : names) {
            System.out.println(name.length());
        }
        System.out.println(counts.get("done"));
    }

    /** 3) 향상된 switch — 화살표와 반환값 */
    public static String statusLabel(String status) {
        return switch (status) {
            case "TODO" -> "대기";
            case "DOING" -> "진행 중";
            case "DONE" -> "완료";
            default -> "알 수 없음";
        };
    }

    /** 4) 패턴 매칭 — instanceof 뒤에 바로 변수를 받는다 */
    public static String describe(Object value) {
        if (value instanceof String s && !s.isBlank()) {
            return "문자열 길이 " + s.length();
        }
        if (value instanceof Integer i) {
            return "정수 " + (i * 2);
        }
        return "기타 타입";
    }
}
