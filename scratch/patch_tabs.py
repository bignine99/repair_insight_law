"""
Patch page.tsx to add 5 new tabs (comparator, map, predictor, report, timeline)
that embed the RAG server pages via iframe.
"""
import re

FILE = '/root/homepage/src/app/repair_insight_law/page.tsx'

with open(FILE, 'r', encoding='utf-8') as f:
    content = f.read()

# === 1. Expand activeTab type ===
old_type = "'chat' | 'dashboard' | 'dashboard2' | 'kg'"
new_type = "'chat' | 'dashboard' | 'dashboard2' | 'kg' | 'comparator' | 'map' | 'predictor' | 'report' | 'timeline'"
content = content.replace(old_type, new_type)
print(f"[1] activeTab type expanded")

# === 2. Add import for new icons (Scale, Map, FileText already imported? check) ===
# Add MapPin, FileBarChart, Clock icons if not present
if 'MapPin' not in content:
    content = content.replace(
        "import { Loader2, Send, Bot, User, Scale, Search, TrendingUp, MessageSquareText, ArrowRight, Database, Brain, BarChart3, Shield, Gavel, FileText, ChevronRight, Home, Globe, X }",
        "import { Loader2, Send, Bot, User, Scale, Search, TrendingUp, MessageSquareText, ArrowRight, Database, Brain, BarChart3, Shield, Gavel, FileText, ChevronRight, Home, Globe, X, MapPin, Clock, FileBarChart }",
    )
    print(f"[2] Added MapPin, Clock, FileBarChart icons")
else:
    print(f"[2] Icons already present, skipping")

# === 3. Add 5 new tab buttons after KG 탐색기 button ===
new_tabs = """
              <button
                type="button"
                onClick={() => setActiveTab('comparator')}
                className={`flex items-center gap-2 px-5 py-2.5 rounded-md text-sm font-bold transition-all duration-200 cursor-pointer select-none ${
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
                className={`flex items-center gap-2 px-5 py-2.5 rounded-md text-sm font-bold transition-all duration-200 cursor-pointer select-none ${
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
                className={`flex items-center gap-2 px-5 py-2.5 rounded-md text-sm font-bold transition-all duration-200 cursor-pointer select-none ${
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
                className={`flex items-center gap-2 px-5 py-2.5 rounded-md text-sm font-bold transition-all duration-200 cursor-pointer select-none ${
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
                className={`flex items-center gap-2 px-5 py-2.5 rounded-md text-sm font-bold transition-all duration-200 cursor-pointer select-none ${
                  activeTab === 'timeline'
                    ? 'bg-white shadow-md text-[#1e3a5f] ring-1 ring-[#1e3a5f]/20'
                    : 'text-slate-500 hover:text-slate-700 hover:bg-white/50'
                }`}
              >
                <Clock className="w-4 h-4" />
                타임라인
              </button>
"""

# Insert after the KG 탐색기 button closing tag
# Find the KG tab button and its closing </button> + newline
kg_marker = "KG 탐색기\n              </button>"
if kg_marker in content:
    content = content.replace(kg_marker, kg_marker + "\n" + new_tabs)
    print(f"[3] Added 5 new tab buttons after KG 탐색기")
else:
    # Try alternative with whitespace
    kg_marker2 = "KG 탐색기\n              </button>\n"
    if kg_marker2 in content:
        content = content.replace(kg_marker2, kg_marker2 + new_tabs)
        print(f"[3] Added 5 new tab buttons (alt match)")
    else:
        print(f"[3] WARNING: Could not find KG 탐색기 marker!")

# === 4. Add iframe content renderers for the new tabs ===
# Find the content rendering section and add new tab conditions
old_content_section = """        ) : activeTab === 'kg' ? (
          <KGExplorer />
        ) : ("""

new_content_section = """        ) : activeTab === 'kg' ? (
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
        ) : ("""

if old_content_section in content:
    content = content.replace(old_content_section, new_content_section)
    print(f"[4] Added iframe renderers for 5 new tabs")
else:
    print(f"[4] WARNING: Could not find content section marker!")

# === 5. Also update the AI 챗봇 tab to use new chatbot design ===
# Replace the chat tab content with iframe to the new chatbot
old_chat_render = """        ) : (
          <div className="flex-1 flex flex-col p-4 md:p-8 max-w-5xl mx-auto w-full overflow-hidden">
            <Card className="flex-1 flex flex-col overflow-hidden shadow-2xl border-t-4 border-t-blue-600 rounded-xl bg-white/95 backdrop-blur-sm">"""

new_chat_render = """        ) : activeTab === 'chat' ? (
          <iframe src="/repair-law/" className="w-full h-full border-0" title="AI 법률자문 챗봇" />
        ) : (
          <div className="flex-1 flex flex-col p-4 md:p-8 max-w-5xl mx-auto w-full overflow-hidden">
            <Card className="flex-1 flex flex-col overflow-hidden shadow-2xl border-t-4 border-t-blue-600 rounded-xl bg-white/95 backdrop-blur-sm">"""

if old_chat_render in content:
    content = content.replace(old_chat_render, new_chat_render)
    print(f"[5] AI 챗봇 탭을 새 디자인 iframe으로 교체")
else:
    print(f"[5] INFO: Chat render section not found for replacement (may already be modified)")

# Write back
with open(FILE, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\n=== PATCH COMPLETE ===")
print(f"File: {FILE}")
print(f"Size: {len(content)} bytes")
