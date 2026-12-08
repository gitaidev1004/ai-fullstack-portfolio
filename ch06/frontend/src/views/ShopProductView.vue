<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '@/api/http'

const route = useRoute()
const productId = Number(route.params.id ?? 1)

const product = ref(null)
const reviews = ref([])
const summary = ref(null)
const loading = ref(false)
const error = ref('')

const finalPrice = computed(() => {
  if (!product.value) return 0
  const p = product.value
  return Math.round(p.price * (100 - p.discount) / 100)
})

function won(n) {
  return n.toLocaleString('ko-KR') + '원'
}

const SENTIMENT_COLOR = {
  긍정: 'var(--green)', 중립: 'var(--muted)', 부정: 'var(--red)',
}

async function load() {
  loading.value = true
  error.value = ''
  try {
    const [p, r, s] = await Promise.all([
      api.get(`/shop/products/${productId}`),
      api.get(`/shop/products/${productId}/reviews`),
      api.get(`/shop/products/${productId}/review-summary`),
    ])
    product.value = p.data
    reviews.value = r.data
    summary.value = s.data
  } catch (e) {
    error.value = '상품 정보를 불러오지 못했습니다'
  } finally {
    loading.value = false
  }
}

async function refreshSummary() {
  const { data } = await api.get(
    `/shop/products/${productId}/review-summary`, {
      params: { force: true },
    })
  summary.value = data
}

async function order() {
  try {
    await api.post('/shop/orders',
                   { productId, quantity: 1 })
    alert('주문이 완료되었습니다.')
  } catch (e) {
    alert('주문에 실패했습니다. 재고를 확인해 주세요.')
  }
}

onMounted(load)
</script>

<template>
  <div class="container" v-if="product">
    <p v-if="error" class="error">{{ error }}</p>

    <div style="display: grid; grid-template-columns: 1fr 320px; gap: 14px">
      <div>
        <!-- 상품 정보 -->
        <div class="card" style="display: flex; gap: 16px">
          <div class="thumb">상품 이미지</div>
          <div style="flex: 1">
            <h2>{{ product.name }}</h2>
            <p class="muted">{{ product.brand }}</p>

            <p class="price">{{ won(finalPrice) }}</p>
            <p v-if="product.discount > 0" class="muted">
              <s>{{ won(product.price) }}</s>
              <span style="color: var(--red); margin-left: 6px">
                {{ product.discount }}% 할인
              </span>
            </p>

            <p class="muted" style="margin-top: 6px">
              별점 {{ product.avgRating }} / 5.0 ·
              리뷰 {{ product.reviewCount }}건 ·
              재고 {{ product.stock }}개
            </p>

            <div style="margin-top: 12px">
              <button>장바구니</button>
              <button class="primary" style="margin-left: 8px"
                      :disabled="product.stock === 0" @click="order">
                {{ product.stock === 0 ? '품절' : '바로 구매' }}
              </button>
            </div>
          </div>
        </div>

        <!-- AI 리뷰 요약 -->
        <div class="card ai" style="margin-top: 14px">
          <div style="display: flex; justify-content: space-between">
            <h3 style="color: var(--primary)">AI 리뷰 요약</h3>
            <button @click="refreshSummary" style="padding: 4px 12px">
              다시 분석
            </button>
          </div>

          <p class="muted">
            리뷰 {{ summary?.reviewCount ?? 0 }}건을 분석했습니다
            <span v-if="summary?.cached">(저장된 결과)</span>
          </p>

          <p style="white-space: pre-wrap; margin-top: 8px">
            {{ summary?.summary }}
          </p>

          <div v-if="summary?.positive !== undefined" class="rates">
            <span class="rate" style="background: var(--green)">
              긍정 {{ summary.positive }}%
            </span>
            <span class="rate" style="background: #6b7280">
              중립 {{ summary.neutral }}%
            </span>
            <span class="rate" style="background: var(--red)">
              부정 {{ summary.negative }}%
            </span>
          </div>
        </div>
      </div>

      <!-- 리뷰 목록 -->
      <div class="card">
        <h3>최근 리뷰</h3>
        <div v-for="r in reviews" :key="r.id" class="review">
          <p>{{ r.content }}</p>
          <p class="muted">
            <span style="color: var(--orange)">
              {{ '★'.repeat(r.rating) }}
            </span>
            <span :style="{ color: SENTIMENT_COLOR[r.sentiment],
                            marginLeft: '6px' }">
              {{ r.sentiment }}
            </span>
          </p>
        </div>
        <p v-if="reviews.length === 0" class="muted">
          아직 리뷰가 없습니다
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.thumb {
  width: 190px; height: 150px; background: #e9edf2;
  border-radius: 8px; display: flex; align-items: center;
  justify-content: center; color: var(--muted); font-size: 13px;
}
.price { font-size: 26px; font-weight: 700; color: var(--red);
         margin-top: 10px; }
.ai { background: #f7f9ff; border-color: var(--primary); }
.rates { display: flex; gap: 8px; margin-top: 12px; }
.rate { color: #fff; font-size: 12px; padding: 3px 10px;
        border-radius: 11px; }
.review { border-bottom: 1px solid var(--line); padding: 9px 0;
          font-size: 13.5px; }
.review:last-child { border-bottom: none; }
</style>
