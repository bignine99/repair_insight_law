"use client";

import { useState, useRef, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Loader2, Send, Bot, User, Scale, Search, TrendingUp, MessageSquareText, ArrowRight, Database, Brain, BarChart3, Shield, Gavel, FileText, ChevronRight, Home, Globe, X, MapPin, Clock, FileBarChart, Lock, Eye, EyeOff, ShieldCheck } from "lucide-react";
import Image from 'next/image';
import Dashboard from './components/Dashboard';
import Dashboard2 from './components/Dashboard2';
import KGExplorer from './components/KGExplorer';

import './landing-effects.css';

/* ══════════════ DATA PIPELINE SECTION ══════════════ */
const PIPELINE_STAGES = [
  {
    id: 'source', step: '01', title: '원본 수집',
    subtitle: 'PDF Collection & OCR',
    metric: '106건', metricLabel: '판결문',
    accent: '#3b82f6',
    detail: {
      desc: '2015~2025년 대한민국 각급 법원 건설 하자소송 판결문 106건을 PDF로 수집하고, OCR 변환을 거쳐 텍스트(.txt)로 전환하였습니다.',
      stats: [
        { label: '총 판결문', value: '106건 (P001~P106)' },
        { label: '원본 형식', value: 'PDF → OCR → TXT' },
        { label: '평균 페이지', value: '약 35페이지' },
        { label: '총 당사자', value: '434명' },
        { label: '총 하자항목', value: '824건' },
        { label: '관할 법원', value: '14개' },
      ],
      challenges: [
        'OCR % 기호 누락 (P104, P106)',
        '한글+특수문자 혼재로 패턴매칭 실패',
        '별지 이미지(30p) 텍스트 미추출',
        'QR 워터마크 텍스트 혼입',
      ],
    },
  },
  {
    id: 'ontology', step: '02', title: '온톨로지 설계',
    subtitle: 'Taxonomy Design',
    metric: '20차원', metricLabel: '분류체계',
    accent: '#8b5cf6',
    detail: {
      desc: '판결문의 비정형 정보를 4개 분류 차원(항목유형, 공종, 위치, 조직)으로 분리하는 온톨로지를 설계하였습니다. 6대 공사분류체계와 83개 대공종을 계층적으로 구성합니다.',
      stats: [
        { label: '분류 차원', value: '20개' },
        { label: '고유 노드', value: '236개' },
        { label: '공사분류', value: '6대 공사' },
        { label: '대공종', value: '83개' },
        { label: '공간 유형', value: '12개' },
        { label: '하자유형', value: '14개' },
      ],
      challenges: [
        '차원 1: 항목 유형 (물리적 하자 / 법적 쟁점 / 비용 산정)',
        '차원 2: 공종 분류 (6대 공사 + 표준 대공종)',
        '차원 3: 위치/공간 (소유구분 x 공간)',
        '차원 4: 조직 (시공사, 보증사, 분양자, 법무법인)',
      ],
    },
  },
  {
    id: 'extract', step: '03', title: '데이터 추출',
    subtitle: '3-Stage Extraction',
    metric: '10h+', metricLabel: '추출 시간',
    accent: '#f59e0b',
    detail: {
      desc: '3단계 추출 프로토콜(자동 패턴매칭 → 반자동 문맥확인 → 수동 역산)을 통해 약 10시간에 걸쳐 106건의 구조화 데이터를 생성하였습니다.',
      stats: [
        { label: 'Phase 1', value: 'P001~P030 (30건) AI 보조 추출' },
        { label: 'Phase 2', value: 'P031~P106 (76건) 배치 스크립트' },
        { label: 'Phase 3', value: 'P001~P106 전수 자동 검증' },
        { label: '1단계', value: 'grep/regex 자동 패턴매칭' },
        { label: '2단계', value: '문맥 확인 (복수 후보 판별)' },
        { label: '3단계', value: '주문 금액 역산 (OCR 미인식)' },
      ],
      challenges: [
        'P080: 85% 검출 → 원고 주장값이었음 (실제 78%)',
        'P104: 30p 별지 이미지 미추출 → 역산 추정',
        'P028: P027 데이터 컨텍스트 오염 발생',
        'P003: 40% 책임제한 — 통계적 이상치 검증',
      ],
    },
  },
  {
    id: 'process', step: '04', title: '1차 가공',
    subtitle: 'Schema Evolution v1→v3',
    metric: '3세대', metricLabel: '스키마 진화',
    accent: '#10b981',
    detail: {
      desc: '스키마를 3세대에 걸쳐 진화시켰습니다. v1(AI 추출 원본) → v2(SQLite 최적화) → v3.0(KG 연동 플랫 구조). 법리적 분기를 포착하기 위해 판시 근거를 자유 텍스트로 상세 기재합니다.',
      stats: [
        { label: 'v1', value: 'P001~P011 AI 추출, cause_profile 중첩' },
        { label: 'v2', value: 'P012~P030 SQLite DB 적재 최적화' },
        { label: 'v3.0', value: 'P001~P106 플랫 구조, KG 연동' },
        { label: '디렉토리', value: 'structured/ + structured_v2/ 이원화' },
        { label: '배치 처리', value: '단건 → 2건 배치로 전환' },
        { label: '핵심 전환', value: '관계형 정규화 → 플랫 구조' },
      ],
      challenges: [
        'v1→v2: 관계형 DB 적재 요건으로 project_id 재부여',
        'v2→v3: KG 구축을 위한 플랫 구조 전환',
        'P055~P057: 배치 스크립트에서 defect_items 누락 발생',
        'case_no 기반 매핑 체계 수립으로 ID 불일치 해결',
      ],
    },
  },
  {
    id: 'cleanse', step: '05', title: '데이터 정제',
    subtitle: 'Quality Assurance',
    metric: '0건', metricLabel: 'CRITICAL 오류',
    accent: '#06b6d4',
    detail: {
      desc: '자동화된 품질검수(audit_all_json.py)를 통해 106건의 데이터를 전수 검증하였습니다. CRITICAL 0건, ERROR 2건(정당한 이상치), WARNING 40건을 확인했습니다.',
      stats: [
        { label: 'CRITICAL', value: '0건' },
        { label: 'ERROR', value: '2건 (P003 40% — 정당한 값)' },
        { label: 'WARNING', value: '40건' },
        { label: '일자 형식 통일', value: '12건 → YYYY-MM-DD' },
        { label: '신뢰도 표준화', value: '"medium-high" → "medium"' },
        { label: '당사자명', value: '공백 제거, 대표자명 분리' },
      ],
      challenges: [
        'project_id 존재 여부 (필수)',
        'parties/defect_items 배열 비어있음 검증',
        'liability_ratio 범위 (0.0 ~ 1.0)',
        'structured vs structured_v2 정합성 비교',
      ],
    },
  },
  {
    id: 'normalize', step: '06', title: '데이터 정규화',
    subtitle: 'Cardinality Optimization',
    metric: '88.9%', metricLabel: '카디널리티 축소',
    accent: '#ec4899',
    detail: {
      desc: '극심한 카디널리티 팽창(631개 → 236개 노드)을 해결하였습니다. 비파괴적 변환, 차원 분리, 산업 표준 준수, 분석 적정 카디널리티의 4가지 원칙을 준수합니다.',
      stats: [
        { label: 'party_role', value: '155 → 6개 (96.1% 축소)' },
        { label: 'location_space', value: '257 → 12개 (95.3% 축소)' },
        { label: 'work_type_major', value: '48 → 12개 (75.0% 축소)' },
        { label: 'defect_type', value: '41 → 14개 (65.9% 축소)' },
        { label: 'judgment_result', value: '39 → 6개 (84.6% 축소)' },
        { label: 'warranty_year', value: '36 → 9개 (75.0% 축소)' },
      ],
      challenges: [
        '원칙 1: 비파괴적 변환 — _raw 접미사로 원본 보존',
        '원칙 2: 차원 분리 — 혼재 정보를 적절한 차원으로',
        '원칙 3: 산업 표준 — 6대 공사분류체계 준수',
        '원칙 4: 분석 적정 — 3~20개 고유값 유지',
      ],
    },
  },
  {
    id: 'storage', step: '07', title: '3종 저장소 적재',
    subtitle: 'SQLite + KG + FAISS',
    metric: '1,456', metricLabel: 'KG 노드',
    accent: '#14b8a6',
    detail: {
      desc: '정규화된 데이터를 3종 저장소에 동시 적재합니다. SQLite(정형 쿼리), Knowledge Graph(관계 추론), FAISS(의미 검색)를 구축하여 Hybrid RAG의 데이터 인프라를 완성합니다.',
      stats: [
        { label: 'SQLite v3', value: '5테이블 · 106건 · 925KB' },
        { label: 'KG 노드', value: '1,456개 (11종 노드 유형)' },
        { label: 'KG 엣지', value: '5,449개 (10종 관계 유형)' },
        { label: 'FAISS 벡터', value: '1,139개 벡터 (14MB)' },
        { label: '임베딩 모델', value: 'Gemini text-embedding-004' },
        { label: '교차 검증', value: 'SQLite ↔ KG 정합성 ALL OK' },
      ],
      challenges: [
        'KG 네임스페이스 버그: graphstruct → graphdrawing 수정',
        'NetworkX → GraphML 직렬화 시 속성 보존',
        'FAISS: DefectItem 단위 청크 분할 전략',
        'Cross-validation: DB 레코드 ↔ KG 노드 수 일치 검증',
      ],
    },
  },
  {
    id: 'rag', step: '08', title: 'Hybrid RAG',
    subtitle: '3-Way Retrieval Engine',
    metric: '3-Way', metricLabel: 'FAISS+SQL+KG',
    accent: '#f97316',
    detail: {
      desc: 'FAISS(의미 검색) + SQL(정형 매칭) + KG(관계 추론) 3채널을 RRF(Reciprocal Rank Fusion)로 융합하여, 단일 엔진으로는 불가능한 다차원 검색을 실현합니다.',
      stats: [
        { label: 'FAISS', value: '의미적 유사 판례 Top 10 검색' },
        { label: 'SQL', value: '정형 메타데이터 정확 매칭' },
        { label: 'KG', value: 'Graph BFS 관계 기반 추론' },
        { label: 'RRF 융합', value: '3채널 → 상위 12건 선별' },
        { label: 'LLM', value: 'Gemini 2.5 Flash-Lite 답변' },
        { label: 'KG 기여', value: '질문에 없던 연관 정보 발견' },
      ],
      challenges: [
        'FAISS = 직관(Intuition): 의미적 유사성 기반 검색',
        'SQL = 기억(Memory): 정확한 필드 매칭 데이터 조회',
        'KG = 추론(Reasoning): 관계 탐색으로 새 정보 발견',
        'RRF 가중치 최적화: 균형 잡힌 결과 융합',
      ],
    },
  },
];

function DataPipelineSection() {
  const [selectedStage, setSelectedStage] = useState<typeof PIPELINE_STAGES[0] | null>(null);
  const [animatedStage, setAnimatedStage] = useState(-1);

  useEffect(() => {
    const timer = setInterval(() => {
      setAnimatedStage(prev => (prev + 1) % PIPELINE_STAGES.length);
    }, 2000);
    return () => clearInterval(timer);
  }, []);

  return (
    <>
      <section className="relative py-24 md:py-32 px-4 overflow-hidden">
        <div className="absolute inset-0 pointer-events-none overflow-hidden">
          <div className="aurora-blob-1 absolute top-[20%] right-[5%] w-[500px] h-[500px] rounded-full opacity-12" style={{ background: 'radial-gradient(circle, rgba(139,92,246,0.15) 0%, transparent 70%)' }} />
        </div>

        <div className="max-w-6xl mx-auto relative z-10">
          <div className="sf text-center mb-6">
            <div className="inline-flex items-center gap-2 glass px-4 py-1.5 rounded-full text-xs mb-6">
              <Database className="w-3.5 h-3.5 text-amber-400" />
              <span className="text-slate-400 uppercase tracking-widest font-medium">Data Engineering Pipeline</span>
            </div>
            <h2 className="text-3xl md:text-4xl font-extrabold mb-4">
              <span className="gradient-shift bg-gradient-to-r from-violet-400 via-blue-300 to-cyan-400 bg-clip-text text-transparent">데이터 파이프라인</span>
            </h2>
            <p className="text-slate-500 text-base max-w-2xl mx-auto">106건의 판결문 PDF를 구조화 데이터로 변환하고 AI 검색 엔진까지 구축하는 8단계 파이프라인. 각 단계를 클릭하면 상세 과정을 확인할 수 있습니다.</p>
          </div>

          {/* Pipeline Flow */}
          <div className="sf sf-d2 grid grid-cols-2 md:grid-cols-4 lg:grid-cols-8 gap-3 mt-16">
            {PIPELINE_STAGES.map((stage, i) => {
              const isActive = animatedStage === i;
              return (
                <div key={stage.id} className="relative">
                  {/* Card */}
                  <button
                    onClick={() => setSelectedStage(stage)}
                    className="w-full group cursor-pointer text-left transition-all duration-500"
                    style={{ transform: isActive ? 'translateY(-4px)' : 'none' }}
                  >
                    <div
                      className="glass rounded-2xl p-5 border transition-all duration-500 relative overflow-hidden"
                      style={{
                        borderColor: isActive ? `${stage.accent}60` : 'rgba(255,255,255,0.08)',
                        boxShadow: isActive ? `0 0 30px ${stage.accent}15, 0 0 60px ${stage.accent}08` : 'none',
                      }}
                    >
                      {/* Glow dot */}
                      <div className="absolute top-3 right-3 w-2 h-2 rounded-full transition-all duration-500" style={{ background: isActive ? stage.accent : 'rgba(255,255,255,0.1)', boxShadow: isActive ? `0 0 8px ${stage.accent}` : 'none' }} />

                      <div className="text-[9px] font-bold uppercase tracking-[0.2em] mb-3" style={{ color: `${stage.accent}90` }}>Stage {stage.step}</div>
                      <h4 className="text-white/90 font-bold text-sm mb-1">{stage.title}</h4>
                      <p className="text-[10px] text-slate-600 mb-4 font-medium">{stage.subtitle}</p>

                      {/* Metric */}
                      <div className="border-t border-white/[0.06] pt-3 mt-auto">
                        <div className="text-xl font-bold font-['Outfit'] text-white/90">{stage.metric}</div>
                        <div className="text-[9px] text-slate-500 uppercase tracking-widest">{stage.metricLabel}</div>
                      </div>

                      {/* Bottom bar */}
                      <div className="absolute bottom-0 left-0 right-0 h-[2px] transition-all duration-1000" style={{ background: isActive ? `linear-gradient(90deg, transparent, ${stage.accent}, transparent)` : 'transparent' }} />
                    </div>
                  </button>

                  {/* Connecting Arrow (hidden on last) */}
                  {i < PIPELINE_STAGES.length - 1 && (
                    <div className="hidden lg:block absolute -right-2.5 top-1/2 -translate-y-1/2 z-20">
                      <ChevronRight className="w-4 h-4 transition-all duration-500" style={{ color: animatedStage === i ? PIPELINE_STAGES[i].accent : 'rgba(255,255,255,0.08)' }} />
                    </div>
                  )}
                </div>
              );
            })}
          </div>

          {/* Flow line */}
          <div className="hidden lg:block relative mt-4">
            <div className="absolute left-[8%] right-[8%] h-[1px] top-0" style={{ background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.06), transparent)' }}>
              <div className="pipeline-pulse absolute top-0 left-0 h-full w-[12.5%] transition-all duration-500" style={{ left: `${(animatedStage / 8) * 100}%`, background: `linear-gradient(90deg, transparent, ${PIPELINE_STAGES[animatedStage >= 0 ? animatedStage : 0].accent}40, transparent)` }} />
            </div>
          </div>

          {/* Summary Stats */}
          <div className="sf sf-d3 grid grid-cols-4 md:grid-cols-8 gap-3 mt-12">
            {[
              { v: '106', u: '건', l: 'PDF 판결문' },
              { v: '20', u: '개', l: '분류 차원' },
              { v: '236', u: '개', l: '고유 노드' },
              { v: '824', u: '건', l: '하자항목' },
              { v: '88.9', u: '%', l: '카디널리티 축소' },
              { v: '1,456', u: '개', l: 'KG 노드' },
              { v: '5,449', u: '개', l: 'KG 엣지' },
              { v: '3-Way', u: '', l: 'Hybrid RAG' },
            ].map(s => (
              <div key={s.l} className="glass rounded-xl p-3 text-center">
                <div className="flex items-baseline justify-center gap-0.5">
                  <span className="text-lg font-bold text-white/90 font-['Outfit']">{s.v}</span>
                  <span className="text-[10px] text-slate-500">{s.u}</span>
                </div>
                <div className="text-[8px] text-slate-600 uppercase tracking-wider mt-1">{s.l}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── MODAL ── */}
      {selectedStage && (
        <div className="fixed inset-0 z-[99999] flex items-center justify-center p-4" onClick={() => setSelectedStage(null)}>
          <div className="absolute inset-0 bg-black/70 backdrop-blur-sm" />
          <div className="relative z-10 w-full max-w-2xl max-h-[85vh] overflow-y-auto rounded-2xl border border-white/10" style={{ background: 'linear-gradient(170deg, #111827 0%, #0f1629 50%, #0a0e1a 100%)' }} onClick={e => e.stopPropagation()}>
            {/* Header */}
            <div className="sticky top-0 z-20 flex items-center justify-between p-6 pb-4 border-b border-white/[0.06]" style={{ background: 'linear-gradient(170deg, #111827 0%, #0f1629 100%)' }}>
              <div>
                <div className="text-[10px] font-bold uppercase tracking-[0.2em] mb-1" style={{ color: selectedStage.accent }}>Stage {selectedStage.step}</div>
                <h3 className="text-xl font-extrabold text-white">{selectedStage.title}</h3>
                <p className="text-xs text-slate-500 mt-0.5 font-medium">{selectedStage.subtitle}</p>
              </div>
              <button onClick={() => setSelectedStage(null)} className="p-2 rounded-xl glass hover:bg-white/10 transition-colors cursor-pointer">
                <X className="w-5 h-5 text-slate-400" />
              </button>
            </div>

            <div className="p-6 space-y-6">
              {/* Description */}
              <p className="text-sm text-slate-300 leading-relaxed">{selectedStage.detail.desc}</p>

              {/* Stats Grid */}
              <div>
                <h4 className="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-3">Key Metrics</h4>
                <div className="grid grid-cols-2 gap-2">
                  {selectedStage.detail.stats.map(s => (
                    <div key={s.label} className="glass rounded-xl p-3 border border-white/[0.04]">
                      <div className="text-[9px] text-slate-500 uppercase tracking-wider mb-1">{s.label}</div>
                      <div className="text-xs text-white/90 font-semibold">{s.value}</div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Challenges / Key Points */}
              <div>
                <h4 className="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-3">
                  {selectedStage.id === 'ontology' ? 'Classification Dimensions' : selectedStage.id === 'normalize' ? 'Normalization Principles' : 'Issues & Challenges'}
                </h4>
                <div className="space-y-2">
                  {selectedStage.detail.challenges.map((c, i) => (
                    <div key={i} className="flex gap-3 items-start">
                      <div className="w-1 h-1 rounded-full mt-1.5 shrink-0" style={{ background: selectedStage.accent }} />
                      <p className="text-xs text-slate-400 leading-relaxed">{c}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Bottom metric */}
              <div className="glass rounded-xl p-4 border border-white/[0.04] flex items-center gap-4">
                <div className="text-3xl font-bold font-['Outfit']" style={{ color: selectedStage.accent }}>{selectedStage.metric}</div>
                <div>
                  <div className="text-xs text-white/80 font-semibold">{selectedStage.metricLabel}</div>
                  <div className="text-[10px] text-slate-500 mt-0.5">{selectedStage.title} 단계 핵심 지표</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </>
  );
}

/* ══════════════ FEATURE SHOWCASE GALLERY ══════════════ */
const FEATURE_SLIDES = [
  {
    img: '/features/image00.jpg',
    title: 'KG-RAG 아키텍처 전체 개요',
    subtitle: 'Second Brain Architecture',
    desc: '기존 RAG의 한계를 넘어 관계 추론으로 진화하는 \'Second Brain\' 아키텍처입니다. FAISS(의미 기반) + SQL(정형 데이터) + KG(관계 추론)를 RRF로 융합하여 심층 통찰력을 제공합니다. 11개 엔티티 간 다차원 교차 분석과 구조적 인사이트(Structural Insight)를 통해 전문가의 사고 과정을 모사합니다.',
    accent: '#3b82f6',
  },
  {
    img: '/features/image01.jpg',
    title: '기존 RAG vs KG-RAG',
    subtitle: 'Paradigm Shift in Search',
    desc: '다차원 지식 그래프가 가져오는 검색 패러다임의 전환을 시각화합니다. 기존 RAG는 직접 매칭에 의존하지만, KG-RAG는 관계 그래프를 통해 질문에 없는 연관 정보까지 능동적으로 발견합니다.',
    accent: '#8b5cf6',
  },
  {
    img: '/features/image02.jpg',
    title: '단편적 탐색의 한계',
    subtitle: 'Limitations of Direct Matching',
    desc: '기존 FAISS + SQL 2-Way 검색의 치명적 제약을 보여줍니다. 질문에 직접 매칭되는 정보만 찾을 수 있어, 유의어나 간접 관계에 있는 핵심 정보를 놓칠 수밖에 없습니다.',
    accent: '#ef4444',
  },
  {
    img: '/features/image03.jpg',
    title: '3-Way Search Architecture',
    subtitle: 'SQL · FAISS · Knowledge Graph',
    desc: 'SQL(정형화된 기억), FAISS(의미적 직관), KG(입체적 추론)의 3가지 엔진을 통합한 완벽한 3-Way 검색 아키텍처입니다. 기존 2-Way 구조를 넘어선 차세대 검색 인프라를 완성했습니다.',
    accent: '#10b981',
  },
  {
    img: '/features/image04.jpg',
    title: 'KG 2-Hop 연쇄 탐색',
    subtitle: 'Chain-of-Thought Reasoning',
    desc: '질문 하나로 프로젝트(P105), 공사유형(방수코킹공사), 위치(지하주차장), 판결결과(REJECTED), 담보연차까지 5개 차원의 노드를 동시에 연결합니다. 2-hop 폭발적 연쇄 도출로 총 698개 관련 노드를 발견합니다.',
    accent: '#f59e0b',
  },
  {
    img: '/features/image05.jpg',
    title: 'Advantage 1. 연쇄적 관계 발견',
    subtitle: 'Associative Discovery',
    desc: '기존 RAG Flow는 \'방수\' 단어 포함 항목만 나열하지만, KG-RAG 능동형 Flow는 허브 노드(방수코킹공사)를 발견하고 연결된 98개 프로젝트의 유사 하자 전체를 추적합니다. 사용자가 물어보지 않았지만 필수적인 정보를 시스템이 능동적으로 발굴합니다.',
    accent: '#22c55e',
  },
  {
    img: '/features/image06.jpg',
    title: 'Advantage 2. 다차원 교차 분석',
    subtitle: 'Cross-dimensional Analysis',
    desc: '11개 Node Types와 5,449개 Edges로 구성된 지식 그래프가 복잡한 복합 쿼리를 처리합니다. 기존 DB(SQL)로는 극도로 복잡한 다중 JOIN이 필요한 분석을, KG는 그래프 엣지를 따라가는 자연스러운 횡단으로 즉각 수행합니다.',
    accent: '#06b6d4',
  },
  {
    img: '/features/image07.jpg',
    title: 'Advantage 3. 구조적 인사이트',
    subtitle: 'Structural Insight',
    desc: '연결의 밀도가 곧 도메인 인사이트입니다. ACCEPTED(475개 연결), 건축공사(471개 연결), 시공불량(206개 연결), 지하주차장(101개 연결) — 데이터베이스 스키마가 알려주지 않는 진실을 KG가 밝힙니다.',
    accent: '#14b8a6',
  },
  {
    img: '/features/image08.jpg',
    title: 'Advantage 4. 교차 검증 신뢰도',
    subtitle: 'Cross-validation via RRF',
    desc: '3개 엔진에서 공통 발견된 정보는 RRF 점수가 폭발적으로 상승하여 LLM에 최우선 전달됩니다. 다중 경로 교차 검증을 통한 데이터의 절대적 신뢰성 확보 및 AI 환각(Hallucination) 원천 차단을 실현합니다.',
    accent: '#a855f7',
  },
  {
    img: '/features/image09.jpg',
    title: 'Advantage 5. 유의어·간접 관계 해소',
    subtitle: 'Implicit Connection Discovery',
    desc: '검색어 \'방수\'로 허브 노드(방수코킹공사)를 발견하면, 코킹·우레탄방수·액체방수 등 유의어와 간접 관계 노드까지 자연스럽게 연결됩니다. 단순 문자열 매칭의 한계를 도메인 지식 관계망으로 완벽히 극복합니다.',
    accent: '#ec4899',
  },
  {
    img: '/features/image10.jpg',
    title: '전문가의 뇌를 모사하다',
    subtitle: 'Human Expert Analogy',
    desc: 'AI를 위한 Second Brain의 완성: KG = 추론(Reasoning)으로 입체적 논리 전개, FAISS = 직관(Intuition)으로 의미적 유사성 기반 뉘앙스 파악, SQL = 기억(Memory)으로 과거 인용된 사건 정보의 정확한 색인을 수행합니다.',
    accent: '#f97316',
  },
  {
    img: '/features/image11.jpg',
    title: '기존 RAG vs KG-RAG 핵심 차이',
    subtitle: 'Information Reproduction vs Knowledge Creation',
    desc: '기존 RAG는 질문에 있는 것을 찾는 수동적 재현(Information Reproduction)에 그치지만, KG-RAG는 질문에 없지만 관련 있는 것까지 찾아내는 능동적 창출(Knowledge Creation)을 실현합니다. 이 차이가 AI 답변의 깊이와 정확도를 근본적으로 바꿉니다.',
    accent: '#eab308',
  },
  {
    img: '/features/image12.jpg',
    title: 'KG-RAG: 제2의 뇌',
    subtitle: 'From 2-Way to 3-Way Intelligence',
    desc: '기존 2-Way RAG(제한적 검색)에서 지능형 3-Way KG-RAG(추론형 검색)으로의 진화를 한 눈에 보여줍니다. 시드 노드에서 1, 2단계 연결을 따라 관련 프로젝트와 판결 경향을 능동 발견하고, 5,449개 엣지를 통한 구조적 통찰과 RRF 알고리즘을 통한 신뢰도 검증으로 최우선 결과를 도출합니다.',
    accent: '#3b82f6',
  },
];

function FeatureShowcaseSection() {
  const [lightboxIdx, setLightboxIdx] = useState<number | null>(null);

  return (
    <>
      <section className="relative py-24 md:py-32 px-4 overflow-hidden">
        {/* Background blobs */}
        <div className="absolute inset-0 pointer-events-none overflow-hidden">
          <div className="aurora-blob-1 absolute top-[10%] left-[5%] w-[500px] h-[500px] rounded-full opacity-10" style={{ background: 'radial-gradient(circle, rgba(59,130,246,0.15) 0%, transparent 70%)' }} />
          <div className="aurora-blob-2 absolute top-[50%] right-[5%] w-[500px] h-[500px] rounded-full opacity-10" style={{ background: 'radial-gradient(circle, rgba(139,92,246,0.12) 0%, transparent 70%)' }} />
          <div className="aurora-blob-3 absolute bottom-[10%] left-[30%] w-[400px] h-[400px] rounded-full opacity-8" style={{ background: 'radial-gradient(circle, rgba(245,158,11,0.1) 0%, transparent 70%)' }} />
        </div>

        <div className="max-w-6xl mx-auto relative z-10">
          {/* Section header */}
          <div className="sf text-center mb-6">
            <div className="inline-flex items-center gap-2 glass px-4 py-1.5 rounded-full text-xs mb-6">
              <Brain className="w-3.5 h-3.5 text-cyan-400" />
              <span className="text-slate-400 uppercase tracking-widest font-medium">KG-RAG Architecture Showcase</span>
            </div>
            <h2 className="text-3xl md:text-4xl font-extrabold mb-4">
              <span className="gradient-shift bg-gradient-to-r from-cyan-400 via-blue-300 to-violet-400 bg-clip-text text-transparent">시스템 특장점</span>
            </h2>
            <p className="text-slate-500 text-base max-w-3xl mx-auto">KG-RAG 아키텍처가 제공하는 차별화된 검색·추론·분석 역량을 13장의 상세 다이어그램으로 확인하세요. 이미지를 클릭하면 확대됩니다.</p>
          </div>

          {/* Feature Cards */}
          <div className="space-y-8 mt-16">
            {FEATURE_SLIDES.map((slide, i) => {
              const isLeft = i % 2 === 0;
              return (
                <div
                  key={slide.img}
                  className={`sf sf-d${(i % 4) + 1} flex flex-col ${isLeft ? 'md:flex-row' : 'md:flex-row-reverse'} gap-6 items-stretch`}
                >
                  {/* Image */}
                  <button
                    onClick={() => setLightboxIdx(i)}
                    className="md:w-[58%] shrink-0 group cursor-pointer relative rounded-2xl overflow-hidden border border-white/[0.08] transition-all duration-500 hover:border-white/20 hover:shadow-2xl"
                    style={{ boxShadow: `0 0 40px ${slide.accent}08` }}
                  >
                    <Image
                      src={slide.img}
                      alt={slide.title}
                      width={900}
                      height={500}
                      className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-[1.03]"
                    />
                    {/* Hover overlay */}
                    <div className="absolute inset-0 bg-black/0 group-hover:bg-black/20 transition-all duration-500 flex items-center justify-center">
                      <div className="opacity-0 group-hover:opacity-100 transition-opacity duration-500 glass px-4 py-2 rounded-full text-xs text-white font-medium flex items-center gap-2">
                        <Search className="w-3.5 h-3.5" />
                        클릭하여 확대
                      </div>
                    </div>
                    {/* Number badge */}
                    <div
                      className="absolute top-4 left-4 w-8 h-8 rounded-lg flex items-center justify-center text-xs font-bold text-white"
                      style={{ background: `${slide.accent}cc` }}
                    >
                      {String(i + 1).padStart(2, '0')}
                    </div>
                  </button>

                  {/* Description */}
                  <div className="md:w-[42%] flex flex-col justify-center glass rounded-2xl p-6 md:p-8 border border-white/[0.06]">
                    <div className="text-[9px] font-bold uppercase tracking-[0.2em] mb-2" style={{ color: slide.accent }}>
                      Feature {String(i + 1).padStart(2, '0')} / {FEATURE_SLIDES.length}
                    </div>
                    <h3 className="text-lg md:text-xl font-extrabold text-white/90 mb-2 leading-snug">{slide.title}</h3>
                    <p className="text-xs text-slate-500 font-medium mb-4">{slide.subtitle}</p>
                    <div className="h-[1px] w-full mb-4" style={{ background: `linear-gradient(90deg, ${slide.accent}30, transparent)` }} />
                    <p className="text-sm text-slate-400 leading-relaxed">{slide.desc}</p>
                    {/* Bottom accent bar */}
                    <div className="mt-auto pt-5">
                      <div className="h-[2px] w-16 rounded-full" style={{ background: `linear-gradient(90deg, ${slide.accent}, transparent)` }} />
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* ── LIGHTBOX MODAL ── */}
      {lightboxIdx !== null && (
        <div className="fixed inset-0 z-[99999] flex items-center justify-center p-4" onClick={() => setLightboxIdx(null)}>
          <div className="absolute inset-0 bg-black/85 backdrop-blur-md" />
          <div className="relative z-10 w-full max-w-5xl" onClick={e => e.stopPropagation()}>
            {/* Close button */}
            <button
              onClick={() => setLightboxIdx(null)}
              className="absolute -top-12 right-0 p-2 rounded-xl glass hover:bg-white/10 transition-colors cursor-pointer z-20"
            >
              <X className="w-6 h-6 text-white" />
            </button>

            {/* Image */}
            <div className="relative rounded-2xl overflow-hidden border border-white/10 shadow-2xl">
              <Image
                src={FEATURE_SLIDES[lightboxIdx].img}
                alt={FEATURE_SLIDES[lightboxIdx].title}
                width={1400}
                height={800}
                className="w-full h-auto"
              />
            </div>

            {/* Caption */}
            <div className="mt-4 text-center">
              <div className="text-[10px] font-bold uppercase tracking-[0.2em] mb-1" style={{ color: FEATURE_SLIDES[lightboxIdx].accent }}>
                {String(lightboxIdx + 1).padStart(2, '0')} / {FEATURE_SLIDES.length}
              </div>
              <h4 className="text-lg font-bold text-white/90">{FEATURE_SLIDES[lightboxIdx].title}</h4>
              <p className="text-xs text-slate-500 mt-1">{FEATURE_SLIDES[lightboxIdx].subtitle}</p>
            </div>

            {/* Navigation */}
            <div className="flex justify-center gap-4 mt-6">
              <button
                onClick={() => setLightboxIdx(prev => prev !== null && prev > 0 ? prev - 1 : FEATURE_SLIDES.length - 1)}
                className="glass px-5 py-2.5 rounded-xl text-sm text-white hover:bg-white/10 transition-colors cursor-pointer font-medium"
              >
                ← 이전
              </button>
              <button
                onClick={() => setLightboxIdx(prev => prev !== null && prev < FEATURE_SLIDES.length - 1 ? prev + 1 : 0)}
                className="glass px-5 py-2.5 rounded-xl text-sm text-white hover:bg-white/10 transition-colors cursor-pointer font-medium"
              >
                다음 →
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  sources?: any[];
}

export default function RepairInsightLawPage() {
  const [view, setView] = useState<'landing' | 'app'>('landing');
  const [activeTab, setActiveTab] = useState<'chat' | 'dashboard' | 'dashboard2' | 'kg' | 'comparator' | 'map' | 'predictor' | 'report' | 'timeline'>('dashboard');
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: 'assistant',
      content: '건설하자 관련 판례 검색 및 법리 분석을 시작합니다. 궁금한 하자 유형이나 사건, 시공사에 대해 질문해 주세요. (예: "롯데건설이 시공한 아파트의 외벽 균열 관련 책임 제한 비율은 주로 어떻게 산정되었어?")'
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);

  // ══════════════ PASSWORD PROTECTION ══════════════
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [showPasswordModal, setShowPasswordModal] = useState(false);
  const [passwordInput, setPasswordInput] = useState('');
  const [passwordError, setPasswordError] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [pendingTab, setPendingTab] = useState<typeof activeTab>('dashboard');

  // Check sessionStorage on mount
  useEffect(() => {
    const authStatus = sessionStorage.getItem('repair_insight_auth');
    if (authStatus === 'authenticated') {
      setIsAuthenticated(true);
    }
  }, []);

  // SHA-256 hash function
  const sha256 = async (text: string): Promise<string> => {
    const encoder = new TextEncoder();
    const data = encoder.encode(text);
    const hashBuffer = await crypto.subtle.digest('SHA-256', data);
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    return hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
  };

  // Password hash (SHA-256)
  const VALID_HASH = '43940da5ef4fd87e998c1c5311a85ddcd5fd5a3985f52cb6606b98f93ac0a342';

  const handleProtectedAccess = (tab: typeof activeTab = 'dashboard') => {
    if (isAuthenticated) {
      setView('app');
      setActiveTab(tab);
      return;
    }
    setPendingTab(tab);
    setPasswordInput('');
    setPasswordError('');
    setShowPassword(false);
    setShowPasswordModal(true);
  };

  const handlePasswordSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!passwordInput.trim()) {
      setPasswordError('비밀번호를 입력해 주세요.');
      return;
    }
    const hash = await sha256(passwordInput);
    if (hash === VALID_HASH) {
      setIsAuthenticated(true);
      sessionStorage.setItem('repair_insight_auth', 'authenticated');
      setShowPasswordModal(false);
      setPasswordInput('');
      setPasswordError('');
      setView('app');
      setActiveTab(pendingTab);
    } else {
      setPasswordError('비밀번호가 일치하지 않습니다.');
      setPasswordInput('');
    }
  };

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;
    const userMsg: Message = { id: Date.now().toString(), role: 'user', content: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);
    try {
      const response = await fetch('/api/repair-insight-law/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          question: userMsg.content,
          history: messages.slice(-6) 
        }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || '검색 중 오류가 발생했습니다.');
      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: data.answer,
        sources: data.sources,
      }]);
    } catch (error: any) {
      setMessages(prev => [...prev, {
        id: Date.now().toString(),
        role: 'assistant',
        content: `오류가 발생했습니다: ${error.message}`
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      onSubmit(e);
    }
  };

  // ========================
  //   🏠 LANDING PAGE (Premium Effects)
  // ========================

  // Scroll Fade IntersectionObserver
  useEffect(() => {
    if (view !== 'landing') return;
    const obs = new IntersectionObserver((entries) => {
      entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('sf-visible'); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -50px 0px' });
    document.querySelectorAll('.sf').forEach(el => obs.observe(el));
    return () => obs.disconnect();
  }, [view]);

  if (view === 'landing') {
    return (
      <div className="landing-page min-h-screen text-white overflow-x-hidden relative" style={{ background: 'linear-gradient(165deg, #0a0e1a 0%, #0f1629 25%, #111827 50%, #0c1220 75%, #080d18 100%)' }}>
        {/* Noise Grain Overlay */}
        <div className="noise-overlay" />

        {/* ══════════════ HERO SECTION ══════════════ */}
        <section className="relative min-h-[100vh] flex items-center justify-center overflow-hidden">
          {/* Background Image + DoF */}
          <div className="absolute inset-0 z-0">
            <Image src="/repair-insight-hero.png" alt="건설하자 AI 분석" fill className="object-cover opacity-20 dof-bg" priority />
            <div className="absolute inset-0" style={{ background:'linear-gradient(to bottom, rgba(10,14,26,0.6) 0%, rgba(15,22,41,0.85) 50%, rgba(8,13,24,0.95) 100%)' }} />
          </div>

          {/* Aurora Background Blobs */}
          <div className="absolute inset-0 z-[1] overflow-hidden pointer-events-none">
            <div className="aurora-blob-1 absolute top-[10%] left-[5%] w-[500px] h-[500px] rounded-full opacity-30" style={{ background:'radial-gradient(circle, rgba(59,130,246,0.25) 0%, transparent 70%)' }} />
            <div className="aurora-blob-2 absolute top-[30%] right-[10%] w-[600px] h-[600px] rounded-full opacity-20" style={{ background:'radial-gradient(circle, rgba(139,92,246,0.2) 0%, transparent 70%)' }} />
            <div className="aurora-blob-3 absolute bottom-[5%] left-[30%] w-[450px] h-[450px] rounded-full opacity-25" style={{ background:'radial-gradient(circle, rgba(245,158,11,0.15) 0%, transparent 70%)' }} />
          </div>

          {/* Morphing Accent Blob */}
          <div className="absolute top-[15%] right-[15%] w-64 h-64 morph-blob opacity-15 z-[1]" style={{ background:'linear-gradient(135deg, rgba(59,130,246,0.3), rgba(139,92,246,0.2))' }} />

          {/* Hero Content */}
          <div className="relative z-10 text-center px-4 max-w-5xl mx-auto">
            <div className="sf inline-flex items-center gap-2 glass px-5 py-2.5 rounded-full text-sm mb-8">
              <Scale className="w-4 h-4 text-amber-400" />
              <span className="text-slate-300 tracking-wider text-xs font-medium uppercase">Ninetynine AI Intelligence</span>
            </div>

            <h1 className="sf sf-d1 text-4xl md:text-6xl lg:text-7xl font-extrabold tracking-tight leading-tight mb-6">
              <span className="gradient-shift bg-gradient-to-r from-amber-300 via-yellow-100 to-amber-400 bg-clip-text text-transparent">
                건설하자분쟁소송
              </span>
              <br />
              <span className="text-white/95">분석AI</span>
            </h1>

            <p className="sf sf-d2 text-base md:text-lg text-slate-400 max-w-3xl mx-auto mb-10 leading-relaxed">
              <strong className="text-white/90">119건의 실제 법원 판결문</strong>을 AI가 학습하여,{' '}
              건설하자 분쟁의 핵심 법리·책임 제한 비율·배상액 산출 근거를 <br className="hidden md:block" />
              <strong className="gradient-shift bg-gradient-to-r from-amber-300 via-yellow-200 to-amber-400 bg-clip-text text-transparent">즉시 검색하고 분석</strong>해 드립니다.
            </p>

            <div className="sf sf-d3 flex flex-col sm:flex-row gap-4 justify-center mb-16">
              <Button
                onClick={() => handleProtectedAccess('dashboard')}
                className="group relative bg-gradient-to-r from-amber-500/90 to-amber-600/90 hover:from-amber-500 hover:to-amber-600 text-white font-bold text-lg px-8 py-6 rounded-xl shadow-2xl shadow-amber-500/20 transition-all duration-300 hover:scale-[1.03] hover:shadow-amber-500/30"
              >
                <BarChart3 className="w-5 h-5 mr-2" />
                종합분석 대시보드
                <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
              </Button>
              <Button
                onClick={() => handleProtectedAccess('chat')}
                className="group glass glass-hover text-white font-bold text-lg px-8 py-6 rounded-xl transition-all duration-300 hover:scale-[1.03]"
              >
                <Brain className="w-5 h-5 mr-2" />
                AI 법리 분석 챗봇
                <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
              </Button>
            </div>

            {/* Stats Bento Grid */}
            <div className="sf sf-d4 grid grid-cols-2 md:grid-cols-4 gap-3 max-w-4xl mx-auto">
              {[
                { value: '119건', label: '학습 판결문', icon: FileText },
                { value: '7,000+', label: '분석 청크', icon: Database },
                { value: '106건', label: '정형 통계 분석', icon: BarChart3 },
                { value: '실시간', label: 'AI 법리 검색', icon: Brain },
              ].map((stat) => (
                <div key={stat.label} className="glass glass-hover bento-card rounded-2xl p-5 text-center cursor-default">
                  <stat.icon className="w-5 h-5 text-amber-400/80 mx-auto mb-2" />
                  <div className="text-2xl md:text-3xl font-bold text-white tracking-tight">{stat.value}</div>
                  <div className="text-[10px] text-slate-500 mt-1 uppercase tracking-widest font-medium">{stat.label}</div>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* ══════════════ ANALYTICS TOOLS SHOWCASE ══════════════ */}
        <section className="relative py-24 md:py-32 px-4 overflow-hidden">
          <div className="absolute inset-0 pointer-events-none overflow-hidden">
            <div className="aurora-blob-1 absolute top-[15%] right-[10%] w-[500px] h-[500px] rounded-full opacity-10" style={{ background: 'radial-gradient(circle, rgba(245,158,11,0.15) 0%, transparent 70%)' }} />
            <div className="aurora-blob-2 absolute bottom-[10%] left-[5%] w-[400px] h-[400px] rounded-full opacity-12" style={{ background: 'radial-gradient(circle, rgba(59,130,246,0.12) 0%, transparent 70%)' }} />
          </div>

          <div className="max-w-6xl mx-auto relative z-10">
            <div className="sf text-center mb-6">
              <div className="inline-flex items-center gap-2 glass px-4 py-1.5 rounded-full text-xs mb-6">
                <BarChart3 className="w-3.5 h-3.5 text-amber-400" />
                <span className="text-slate-400 uppercase tracking-widest font-medium">Premium Analytics Suite</span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold mb-4">
                <span className="gradient-shift bg-gradient-to-r from-amber-400 via-orange-300 to-rose-400 bg-clip-text text-transparent">10가지 분석 도구</span>
              </h2>
              <p className="text-slate-500 text-base max-w-3xl mx-auto">건설하자 분쟁의 모든 차원을 분석하는 전문 도구 모음. AI 챗봇부터 지리 기반 판례 지도까지, 데이터 기반의 의사결정을 지원합니다.</p>
            </div>

            <div className="sf sf-d1 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mt-16">
              {[
                { icon: TrendingUp, title: '종합분석 대시보드', desc: '106건 판결 데이터의 거시적 트렌드를 한눈에. 판결금액 분포, 시공사별 소송 현황, 법원별 판결 경향 등 9개 차트를 제공합니다.', accent: '#3b82f6', tag: 'OVERVIEW' },
                { icon: BarChart3, title: '세부분석 대시보드', desc: '하자유형, 보증연차, 취약점 히트맵 등 14개 세부 분석 탭으로 판결 패턴의 미시적 구조를 파헤칩니다.', accent: '#8b5cf6', tag: 'DEEP DIVE' },
                { icon: MessageSquareText, title: 'AI 법률자문 챗봇', desc: '자연어로 질문하면 119건 판결문에서 근거를 검색하여 즉시 답변. FAISS+SQL+KG 3-Way RAG 엔진이 출처와 함께 제공합니다.', accent: '#10b981', tag: 'RAG AI' },
                { icon: Globe, title: 'KG 탐색기', desc: '1,456개 노드와 5,449개 엣지로 구성된 지식 그래프를 인터랙티브하게 탐색. 판례 간 숨겨진 관계를 시각적으로 발견합니다.', accent: '#06b6d4', tag: 'KNOWLEDGE GRAPH' },
                { icon: Scale, title: '판례비교 분석기', desc: '두 건의 판례를 나란히 비교하여 하자유형, 책임비율, 판결금액, 시공사 대응의 차이를 정량적으로 분석합니다.', accent: '#f59e0b', tag: 'COMPARATOR' },
                { icon: MapPin, title: '판례분포 지도', desc: '전국 106건의 소송을 지리적으로 시각화. 지역별·법원별 판결 경향과 클러스터 패턴을 지도 위에서 확인합니다.', accent: '#22c55e', tag: 'GEO MAP' },
                { icon: Search, title: '판결예측 시뮬레이터', desc: '하자유형, 시공사, 법원, 세대수 등 조건을 입력하면 유사 판례 기반으로 예상 책임비율과 판결금액을 시뮬레이션합니다.', accent: '#ef4444', tag: 'PREDICTOR' },
                { icon: FileBarChart, title: 'AI 리포트 생성기', desc: '프로젝트를 선택하면 하자 분석, 법리 검토, 리스크 평가를 포함한 전문 분석 보고서를 AI가 자동 생성합니다.', accent: '#a855f7', tag: 'AUTO REPORT' },
                { icon: Clock, title: '법리 타임라인', desc: '2014~2025년 판결의 시간축 분석. 책임비율 추이, 법리 분기점, 시공사별 판결 변동을 버블 차트로 추적합니다.', accent: '#ec4899', tag: 'TIMELINE' },
                { icon: Shield, title: '취약점 히트맵', desc: '공종×위치×하자유형의 3차원 매트릭스로 가장 빈번한 하자 발생 패턴과 고위험 조합을 시각화합니다.', accent: '#14b8a6', tag: 'HEATMAP' },
              ].map((tool, i) => (
                <div key={tool.title} className={`sf sf-d${(i % 4) + 1} group glass rounded-2xl p-6 border border-white/[0.06] cursor-default transition-all duration-500 hover:border-white/20 relative overflow-hidden`} style={{ background: 'rgba(255,255,255,0.02)' }}>
                  <div className="absolute inset-0 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none" style={{ boxShadow: `inset 0 0 60px ${tool.accent}10, 0 0 30px ${tool.accent}05` }} />
                  <div className="text-[8px] font-bold uppercase tracking-[0.15em] mb-4 px-2 py-0.5 rounded-full inline-block" style={{ color: tool.accent, background: `${tool.accent}12`, border: `1px solid ${tool.accent}25` }}>{tool.tag}</div>
                  <div className="w-10 h-10 rounded-xl flex items-center justify-center mb-4 transition-all duration-300 group-hover:scale-110" style={{ background: `${tool.accent}15`, border: `1px solid ${tool.accent}25` }}>
                    <tool.icon className="w-5 h-5" style={{ color: tool.accent }} />
                  </div>
                  <h3 className="text-sm font-bold text-white/90 mb-2 leading-snug">{tool.title}</h3>
                  <p className="text-[11px] text-slate-500 leading-relaxed">{tool.desc}</p>
                  <div className="absolute bottom-0 left-0 right-0 h-[2px] opacity-0 group-hover:opacity-100 transition-all duration-500" style={{ background: `linear-gradient(90deg, transparent, ${tool.accent}, transparent)` }} />
                </div>
              ))}
            </div>

            <div className="sf sf-d3 mt-12 glass rounded-2xl p-6 md:p-8 border border-white/[0.06]">
              <div className="flex flex-col md:flex-row items-center justify-between gap-6">
                <div className="flex-1 text-center md:text-left">
                  <h3 className="text-lg font-bold text-white/90 mb-2">모든 도구가 하나의 플랫폼에</h3>
                  <p className="text-sm text-slate-500">판례 검색부터 예측 시뮬레이션까지, 건설하자 분쟁의 전 과정을 데이터 기반으로 분석합니다. 10가지 전문 도구가 유기적으로 연결되어 종합적인 법률 인사이트를 제공합니다.</p>
                </div>
                <div className="flex gap-3">
                  <Button onClick={() => handleProtectedAccess('dashboard')} className="group bg-gradient-to-r from-amber-500/90 to-amber-600/90 hover:from-amber-500 hover:to-amber-600 text-white font-bold px-6 py-5 rounded-xl shadow-lg shadow-amber-500/15 transition-all duration-300 hover:scale-[1.03]">
                    <BarChart3 className="w-4 h-4 mr-2" />대시보드 시작<ArrowRight className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" />
                  </Button>
                  <Button onClick={() => handleProtectedAccess('chat')} className="group glass glass-hover text-white font-bold px-6 py-5 rounded-xl transition-all duration-300 hover:scale-[1.03]">
                    <Brain className="w-4 h-4 mr-2" />AI 챗봇<ArrowRight className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" />
                  </Button>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* ══════════════ FEATURES - DYNAMIC BENTO GRID ══════════════ */}
        <section className="relative py-24 md:py-32 px-4 overflow-hidden">
          <div className="absolute inset-0 pointer-events-none overflow-hidden z-0">
            <div className="aurora-blob-2 absolute top-0 left-[20%] w-[400px] h-[400px] rounded-full opacity-15" style={{ background:'radial-gradient(circle, rgba(59,130,246,0.2) 0%, transparent 70%)' }} />
          </div>

          <div className="max-w-6xl mx-auto relative z-10">
            <div className="sf text-center mb-6">
              <div className="inline-flex items-center gap-2 glass px-4 py-1.5 rounded-full text-xs mb-6">
                <Brain className="w-3.5 h-3.5 text-blue-400" />
                <span className="text-slate-400 uppercase tracking-widest font-medium">Core Technology</span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold mb-4">
                <span className="gradient-shift bg-gradient-to-r from-blue-400 via-indigo-300 to-blue-500 bg-clip-text text-transparent">핵심 기능</span>
              </h2>
              <p className="text-slate-500 text-base max-w-3xl mx-auto">건설하자 분쟁 해결을 위한 최첨단 AI 기술 스택. 벡터 검색, 지식 그래프, 정형 데이터 분석을 융합하여 변호사급 법률 분석을 자동화합니다.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-[1px] bg-white/[0.06] rounded-2xl overflow-hidden border border-white/[0.06]">
              {[
                { icon: Brain, title: 'KG-RAG 기반 판례 검색', desc: 'FAISS 벡터 임베딩 + Knowledge Graph + SQL 3-Way 하이브리드 검색으로 119건 판결문에서 0.1초 만에 최적의 법리를 발견합니다. 질문에 없지만 관련 있는 정보까지 능동적으로 발굴하는 차세대 검색 엔진입니다.', accent: '#3b82f6' },
                { icon: BarChart3, title: '다차원 정형 데이터 분석', desc: '106건의 판결 메타데이터를 23개 분석 탭에서 정량적으로 시각화합니다. 시공사별 소송 현황, 법원별 판결 경향, 하자유형 분포, 보증연차 패턴 등을 토큰 비용 없이 즉시 확인합니다.', accent: '#f59e0b' },
                { icon: Shield, title: '책임제한 비율 예측 분석', desc: '자연노화, 유지관리 소홀, 환경적 요인 등 재판부의 책임 감액 패턴을 데이터로 분석합니다. 60~90% 범위의 비율 분포와 시공사·법원별 경향을 파악하여 사전적 리스크 예측에 활용합니다.', accent: '#10b981' },
                { icon: Database, title: '3종 저장소 인프라', desc: 'SQLite v3(5테이블 정형 쿼리) + Knowledge Graph(1,456노드, 5,449엣지 관계 추론) + FAISS(1,139벡터 의미 검색)를 동시 운용합니다. RRF 알고리즘으로 3채널의 결과를 최적 융합합니다.', accent: '#8b5cf6' },
                { icon: Gavel, title: '판결 트렌드 시계열 분석', desc: '2014~2025년 11년간의 판결 흐름을 시간축으로 추적합니다. 책임비율 변동 추이, 법리 분기점 감지, 시공사별 판결금액 변화를 버블 차트와 타임라인으로 시각화하여 미래 판결 방향을 예측합니다.', accent: '#ec4899' },
                { icon: Globe, title: '지식 그래프 관계 추론', desc: '11개 노드 유형과 10개 관계 유형으로 구성된 도메인 Knowledge Graph가 판례 간 숨겨진 패턴을 발견합니다. 2-Hop 연쇄 탐색으로 질문 하나에서 최대 698개 관련 노드를 동시 발견합니다.', accent: '#06b6d4' },
              ].map((f, i) => (
                <div key={f.title} className={`sf sf-d${(i%3)+1} bento-card glass p-8 md:p-10 group cursor-default relative`} style={{ background:'rgba(255,255,255,0.02)' }}>
                  <div className="w-12 h-12 rounded-xl flex items-center justify-center mb-6 transition-colors duration-300" style={{ background:`${f.accent}18`, border:`1px solid ${f.accent}30` }}>
                    <f.icon className="w-6 h-6" style={{ color: f.accent }} />
                  </div>
                  <h3 className="text-lg font-bold mb-3 text-white/90">{f.title}</h3>
                  <p className="text-slate-500 leading-relaxed text-sm">{f.desc}</p>
                  <div className="absolute inset-0 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none" style={{ boxShadow:`inset 0 0 60px ${f.accent}08` }} />
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* ══════════════ DATA PIPELINE ══════════════ */}
        <DataPipelineSection />

        {/* ══════════════ HOW IT WORKS ══════════════ */}
        <section className="relative py-24 md:py-32 px-4 overflow-hidden">
          <div className="absolute inset-0 pointer-events-none">
            <div className="aurora-blob-3 absolute bottom-0 right-[10%] w-[500px] h-[500px] rounded-full opacity-10" style={{ background:'radial-gradient(circle, rgba(245,158,11,0.15) 0%, transparent 70%)' }} />
            <div className="aurora-blob-1 absolute top-[20%] left-[5%] w-[400px] h-[400px] rounded-full opacity-8" style={{ background:'radial-gradient(circle, rgba(59,130,246,0.1) 0%, transparent 70%)' }} />
          </div>

          <div className="max-w-6xl mx-auto relative z-10">
            <div className="sf text-center mb-6">
              <div className="inline-flex items-center gap-2 glass px-4 py-1.5 rounded-full text-xs mb-6">
                <Search className="w-3.5 h-3.5 text-amber-400" />
                <span className="text-slate-400 uppercase tracking-widest font-medium">3-Way Hybrid RAG Engine</span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold mb-4">
                <span className="gradient-shift bg-gradient-to-r from-amber-400 via-yellow-200 to-amber-500 bg-clip-text text-transparent">작동 원리</span>
              </h2>
              <p className="text-slate-500 text-base max-w-3xl mx-auto">질문 하나로 FAISS(의미 검색) + SQL(정형 매칭) + Knowledge Graph(관계 추론) 3개 엔진이 동시에 작동하여, 단일 검색으로는 불가능한 다차원 법률 분석을 실현합니다.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-6 gap-4 mt-16">
              {[
                { step: '01', title: '자연어 질문', desc: '건설하자 관련 법리 질문을 일상 언어로 입력합니다. 복잡한 검색어 조합이 필요 없습니다.', icon: MessageSquareText, accent: '#3b82f6' },
                { step: '02', title: '3-Way 동시 검색', desc: 'FAISS가 의미적 유사 판례를, SQL이 정형 메타데이터를, KG가 관계 기반 연관 정보를 동시에 탐색합니다.', icon: Search, accent: '#8b5cf6' },
                { step: '03', title: 'RRF 결과 융합', desc: '3개 채널의 검색 결과를 Reciprocal Rank Fusion 알고리즘으로 융합하여 최적의 상위 12건을 선별합니다.', icon: Database, accent: '#f59e0b' },
                { step: '04', title: 'LLM 법리 분석', desc: 'Gemini 2.5 Flash-Lite가 선별된 판례를 분석하여 법리 근거, 유사 사례, 책임비율 패턴을 종합 답변합니다.', icon: Brain, accent: '#10b981' },
                { step: '05', title: '출처 투명 제공', desc: '사건번호, 법원명, 시공사, 판결금액 등 메타데이터와 유사도 점수를 근거와 함께 투명하게 제시합니다.', icon: Gavel, accent: '#ec4899' },
                { step: '06', title: '교차 검증', desc: '3개 엔진에서 공통 발견된 정보는 RRF 점수가 상승하여 AI 환각(Hallucination)을 원천 차단합니다.', icon: Shield, accent: '#06b6d4' },
              ].map((s, i) => (
                <div key={s.step} className={`sf sf-d${(i%4)+1} relative glass glass-hover bento-card rounded-2xl p-5 text-center cursor-default`}>
                  <div className="text-[10px] font-bold mb-3 uppercase tracking-[0.2em]" style={{ color: `${s.accent}90` }}>Step {s.step}</div>
                  <div className="w-12 h-12 rounded-2xl glass flex items-center justify-center mx-auto mb-4" style={{ border: `1px solid ${s.accent}25` }}>
                    <s.icon className="w-5 h-5" style={{ color: s.accent }} />
                  </div>
                  <h4 className="text-white/90 font-bold mb-2 text-sm">{s.title}</h4>
                  <p className="text-slate-500 text-[11px] leading-relaxed">{s.desc}</p>
                  {i < 5 && <ChevronRight className="hidden lg:block absolute -right-2.5 top-1/2 -translate-y-1/2 w-4 h-4 text-white/10" />}
                </div>
              ))}
            </div>

            {/* Tech Stack Summary */}
            <div className="sf sf-d3 grid grid-cols-2 md:grid-cols-4 gap-3 mt-12">
              {[
                { v: 'Gemini 2.5', l: 'Flash-Lite LLM', accent: '#3b82f6' },
                { v: 'text-embedding', l: '004 벡터 모델', accent: '#8b5cf6' },
                { v: '7,000+', l: '분석 청크', accent: '#f59e0b' },
                { v: '< 3초', l: '평균 응답 시간', accent: '#10b981' },
              ].map(s => (
                <div key={s.l} className="glass rounded-xl p-4 text-center border border-white/[0.04]">
                  <div className="text-lg font-bold font-['Outfit'] text-white/90">{s.v}</div>
                  <div className="text-[9px] uppercase tracking-wider mt-1" style={{ color: `${s.accent}90` }}>{s.l}</div>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* ══════════════ FEATURE SHOWCASE GALLERY ══════════════ */}
        <FeatureShowcaseSection />

        {/* ══════════════ CTA ══════════════ */}
        <section className="relative py-24 px-4 overflow-hidden">
          <div className="absolute inset-0 pointer-events-none overflow-hidden">
            <div className="aurora-blob-1 absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] rounded-full opacity-12" style={{ background:'radial-gradient(circle, rgba(245,158,11,0.12) 0%, transparent 70%)' }} />
          </div>
          <div className="sf max-w-3xl mx-auto text-center relative z-10">
            <h2 className="text-3xl md:text-4xl font-extrabold mb-6 text-white/95">지금 바로 시작하세요</h2>
            <p className="text-slate-500 mb-10 text-base">119건의 실제 판결문 데이터가 당신의 법률 분석을 혁신합니다.</p>
            <Button
              onClick={() => handleProtectedAccess('dashboard')}
              className="group relative bg-gradient-to-r from-amber-500/90 to-amber-600/90 hover:from-amber-500 hover:to-amber-600 text-white font-bold text-lg px-10 py-6 rounded-xl shadow-2xl shadow-amber-500/15 transition-all duration-300 hover:scale-[1.03] hover:shadow-amber-500/25"
            >
              분석 시작하기
              <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
            </Button>
          </div>
        </section>

        {/* Footer */}
        <footer className="border-t border-white/[0.06] py-8 px-4 relative z-10">
          <div className="max-w-6xl mx-auto flex flex-col items-center gap-3">
            <a href="https://www.ninetynine99.co.kr/" target="_blank" rel="noopener noreferrer" className="text-slate-500 hover:text-amber-400 text-xs tracking-wider transition-colors">https://www.ninetynine99.co.kr/</a>
            <div className="text-[11px] text-slate-600 tracking-wider">2026 &copy; All Right Reserved by Ninetynine Inc.</div>
          </div>
        </footer>

        {/* ══════════════ PASSWORD MODAL ══════════════ */}
        {showPasswordModal && (
          <div className="fixed inset-0 z-[99999] flex items-center justify-center p-4" onClick={() => setShowPasswordModal(false)}>
            <div className="absolute inset-0 bg-black/60 backdrop-blur-md" />
            <div
              className="relative z-10 w-full max-w-md rounded-2xl border border-white/10 p-8 shadow-2xl"
              style={{ background: 'linear-gradient(170deg, rgba(17,24,39,0.97) 0%, rgba(15,22,41,0.98) 50%, rgba(10,14,26,0.99) 100%)' }}
              onClick={e => e.stopPropagation()}
            >
              {/* Close button */}
              <button
                onClick={() => setShowPasswordModal(false)}
                className="absolute top-4 right-4 p-2 rounded-xl glass hover:bg-white/10 transition-colors cursor-pointer"
              >
                <X className="w-5 h-5 text-slate-400" />
              </button>

              {/* Icon */}
              <div className="flex justify-center mb-6">
                <div className="w-16 h-16 rounded-2xl bg-gradient-to-br from-amber-500/20 to-amber-600/10 border border-amber-500/20 flex items-center justify-center">
                  <Lock className="w-8 h-8 text-amber-400" />
                </div>
              </div>

              {/* Title */}
              <h3 className="text-xl font-extrabold text-white/95 text-center mb-2">인증이 필요합니다</h3>
              <p className="text-sm text-slate-500 text-center mb-8">분석 도구에 접근하려면 비밀번호를 입력하세요.</p>

              {/* Form */}
              <form onSubmit={handlePasswordSubmit} className="space-y-4">
                <div className="relative">
                  <input
                    type={showPassword ? 'text' : 'password'}
                    value={passwordInput}
                    onChange={(e) => { setPasswordInput(e.target.value); setPasswordError(''); }}
                    placeholder="비밀번호 입력"
                    className="w-full px-4 py-3.5 rounded-xl bg-white/5 border border-white/10 text-white placeholder-slate-600 text-sm font-medium focus:outline-none focus:border-amber-500/50 focus:ring-2 focus:ring-amber-500/20 transition-all pr-12"
                    autoFocus
                  />
                  <button
                    type="button"
                    onClick={() => setShowPassword(!showPassword)}
                    className="absolute right-3 top-1/2 -translate-y-1/2 p-1 rounded-lg hover:bg-white/10 transition-colors cursor-pointer"
                  >
                    {showPassword ? <EyeOff className="w-4 h-4 text-slate-500" /> : <Eye className="w-4 h-4 text-slate-500" />}
                  </button>
                </div>

                {/* Error */}
                {passwordError && (
                  <div className="flex items-center gap-2 text-red-400 text-xs font-medium bg-red-500/10 border border-red-500/20 rounded-lg px-3 py-2">
                    <Shield className="w-3.5 h-3.5 shrink-0" />
                    {passwordError}
                  </div>
                )}

                <button
                  type="submit"
                  className="w-full py-3.5 rounded-xl bg-gradient-to-r from-amber-500 to-amber-600 hover:from-amber-400 hover:to-amber-500 text-white font-bold text-sm transition-all duration-300 hover:shadow-lg hover:shadow-amber-500/20 flex items-center justify-center gap-2 cursor-pointer"
                >
                  <ShieldCheck className="w-4 h-4" />
                  인증 후 접속
                </button>
              </form>

              {/* Info */}
              <p className="text-[10px] text-slate-600 text-center mt-6 tracking-wider uppercase">Repair Insight Law — Authorized Access Only</p>
            </div>
          </div>
        )}
      </div>
    );
  }

  // ========================
  //   📊 APP (Dashboard / Chat)
  // ========================
  return (
    <div className="fixed inset-0 flex flex-col bg-[#f0f4f8] z-[9999] text-[13px]">
      {/* Tab Bar — Single unified navigation */}
      <div className="bg-white border-b border-slate-200 shadow-sm sticky top-0 z-50 shrink-0">
        <div className="w-full px-4 md:px-6 py-3 flex items-center">
          {/* 좌: 홈 버튼 */}
          <button
            type="button"
            onClick={() => setView('landing')}
            className="flex items-center gap-2 shrink-0 mr-4 px-4 py-2.5 rounded-lg text-sm font-bold text-[#1e3a5f] bg-[#1e3a5f]/5 hover:bg-[#1e3a5f]/10 border border-[#1e3a5f]/15 transition-all cursor-pointer"
          >
            <Home className="w-4 h-4" />
            <span className="hidden md:inline">홈</span>
          </button>
          {/* 중: 탭 버튼 (가운데 정렬) */}
          <div className="flex-1 flex justify-center">
            <div className="flex bg-slate-100 p-1 rounded-lg border border-slate-200">
              <button
                type="button"
                onClick={() => setActiveTab('dashboard')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'dashboard'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <TrendingUp className="w-3.5 h-3.5" />
                종합분석대시보드
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('dashboard2')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'dashboard2'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <BarChart3 className="w-3.5 h-3.5" />
                세부분석대시보드
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('chat')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'chat'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <MessageSquareText className="w-3.5 h-3.5" />
                AI법률자문
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('kg')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'kg'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <Globe className="w-3.5 h-3.5" />
                KG탐색기
              </button>

              <button
                type="button"
                onClick={() => setActiveTab('comparator')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'comparator'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <Scale className="w-4 h-4" />
                판례비교
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('map')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'map'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <MapPin className="w-4 h-4" />
                판례지도
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('predictor')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'predictor'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <Search className="w-4 h-4" />
                판결예측
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('report')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'report'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <FileText className="w-4 h-4" />
                AI리포트
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('timeline')}
                className={`flex items-center gap-2 px-4 py-2.5 rounded-md text-xs font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'timeline'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <Clock className="w-4 h-4" />
                타임라인
              </button>


            </div>
          </div>
          {/* 우: 기술 스택 */}
          <div className="hidden md:flex flex-col items-end shrink-0 text-[10px] text-slate-400 leading-relaxed">
            <span>Ninetynine&apos;s Data Cube Engine</span>
            <span>Knowledge Graph based Hybrid Rag</span>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {activeTab === 'dashboard' ? (
          <Dashboard onGoLanding={() => setView('landing')} />
        ) : activeTab === 'dashboard2' ? (
          <Dashboard2 onGoLanding={() => setView('landing')} />
        ) : activeTab === 'kg' ? (
          <KGExplorer />
        ) : activeTab === 'comparator' ? (
          <iframe src="/repair-law/compare" className="w-full h-full border-0" title="판례 비교 분석기" />
        ) : activeTab === 'map' ? (
          <iframe src="/repair-law/map" className="w-full h-full border-0" title="판례 분포 지도" />
        ) : activeTab === 'predictor' ? (
          <iframe src="/repair-law/predict" className="w-full h-full border-0" title="판결 예측 시뮬레이터" />
        ) : activeTab === 'report' ? (
          <iframe src="/repair-law/report" className="w-full h-full border-0" title="AI 리포트 생성기" />
        ) : activeTab === 'timeline' ? (
          <iframe src="/repair-law/timeline" className="w-full h-full border-0" title="법리 타임라인" />
        ) : activeTab === 'chat' ? (
          <iframe src="/repair-law/" className="w-full h-full border-0" title="AI 법률자문 챗봇" />
        ) : (
          <div className="flex-1 flex flex-col p-4 md:p-8 max-w-5xl mx-auto w-full overflow-hidden">
            <Card className="flex-1 flex flex-col overflow-hidden shadow-2xl border-t-4 border-t-blue-600 rounded-xl bg-white/95 backdrop-blur-sm">
              <div className="flex-1 overflow-y-auto p-4" ref={scrollRef}>
                <div className="space-y-6">
                  {messages.map((message) => (
                    <div
                      key={message.id}
                      className={`flex gap-4 ${message.role === 'user' ? 'flex-row-reverse' : ''}`}
                    >
                      <div className={`flex shrink-0 w-10 h-10 rounded-full border items-center justify-center ${message.role === 'user' ? 'bg-slate-100 border-slate-300 text-slate-600' : 'bg-blue-100 border-blue-200 text-blue-700'}`}>
                        {message.role === 'user' ? <User className="w-6 h-6 m-auto" /> : <Bot className="w-6 h-6 m-auto" />}
                      </div>
                      <div className={`flex flex-col gap-2 max-w-[80%] ${message.role === 'user' ? 'items-end' : 'items-start'}`}>
                        <div className={`p-4 rounded-2xl shadow-sm text-sm sm:text-base leading-relaxed ${
                          message.role === 'user'
                            ? 'bg-blue-600 text-white rounded-tr-sm'
                            : 'bg-white border rounded-tl-sm text-slate-800 whitespace-pre-wrap'
                        }`}>
                          {message.content}
                        </div>
                        {message.sources && message.sources.length > 0 && (
                          <div className="bg-slate-50 border border-slate-200 rounded-lg p-3 w-full mt-2">
                            <p className="text-xs font-semibold text-slate-500 mb-2">🔍 검색된 관련 판례 (상위 {message.sources.length}건)</p>
                            <ul className="space-y-1.5 list-disc list-inside text-xs text-slate-600">
                              {message.sources.map((src: any, idx: number) => (
                                <li key={idx} className="truncate" title={`${src.case_no || src.project_id} | ${src.court || ''} | ${src.constructor || ''}`}>
                                  <span className="font-medium">{src.case_no || src.project_id}</span> {src.court ? `(${src.court})` : ''} {src.constructor ? `- ${src.constructor}` : ''}
                                  {src.score !== undefined && (
                                    <span className="text-blue-500 ml-2">[{src.score.toFixed(2)}]</span>
                                  )}
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                  {isLoading && (
                    <div className="flex gap-4">
                      <div className="flex shrink-0 w-10 h-10 border rounded-full bg-blue-100 border-blue-200 text-blue-700 items-center justify-center">
                        <Bot className="w-6 h-6 m-auto" />
                      </div>
                      <div className="p-4 rounded-2xl shadow-sm bg-white border rounded-tl-sm text-slate-500 flex items-center gap-2">
                        <Loader2 className="w-4 h-4 animate-spin" />
                        판례 아카이브에서 유사한 법리 정보를 탐색하고 판별 중입니다...
                      </div>
                    </div>
                  )}
                </div>
              </div>
              <div className="p-4 bg-slate-50 border-t">
                <form onSubmit={onSubmit} className="flex gap-4 items-end">
                  <Textarea
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                    placeholder="질문을 입력하세요... (Shift + Enter로 줄바꿈)"
                    className="resize-none min-h-[60px] max-h-[200px] border-slate-300 focus-visible:ring-blue-500 rounded-xl"
                    disabled={isLoading}
                  />
                  <Button
                    type="submit"
                    disabled={isLoading || !input.trim()}
                    className="h-[60px] px-6 rounded-xl bg-blue-600 hover:bg-blue-700 transition-colors"
                  >
                    <Send className="w-5 h-5 text-white" />
                  </Button>
                </form>
              </div>
            </Card>
          </div>
        )}
      </div>
    </div>
  );
}
