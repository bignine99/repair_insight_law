"""D3.js HTML 시각화 생성 스크립트"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

BASE = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
DATA_PATH = os.path.join(BASE, 'graph', 'kg_d3_data.json')
OUT_PATH = os.path.join(BASE, 'graph', 'kg_interactive.html')

with open(DATA_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

overview = data['overview']
stats = data['stats']
details = data['project_details']

# Inline the overview data
nodes_json = json.dumps(overview['nodes'], ensure_ascii=False)
edges_json = json.dumps(overview['edges'], ensure_ascii=False)
details_json = json.dumps(details, ensure_ascii=False)
stats_json = json.dumps(stats, ensure_ascii=False)

html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>건설하자 소송 Knowledge Graph — D3.js 인터랙티브</title>
<script src="https://d3js.org/d3.v7.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#0f0f1a;color:#e0e0e0;font-family:'Segoe UI',sans-serif;overflow:hidden;height:100vh}}
#app{{display:flex;height:100vh}}
#sidebar{{width:340px;background:#161625;border-right:1px solid #2a2a4a;display:flex;flex-direction:column;z-index:10}}
#sidebar h2{{padding:16px;font-size:15px;color:#8b8bff;border-bottom:1px solid #2a2a4a;text-align:center}}
#search-box{{padding:8px 12px}}
#search-box input{{width:100%;padding:8px 12px;background:#1e1e35;border:1px solid #3a3a5a;border-radius:6px;color:#fff;font-size:13px}}
#filters{{padding:8px 12px;border-bottom:1px solid #2a2a4a;display:flex;flex-wrap:wrap;gap:4px}}
.filter-btn{{padding:4px 8px;border-radius:12px;border:1px solid #3a3a5a;background:transparent;color:#aaa;font-size:11px;cursor:pointer;transition:.2s}}
.filter-btn.active{{border-color:var(--fc);color:var(--fc);background:rgba(255,255,255,.05)}}
#stats-panel{{padding:12px;font-size:12px;color:#888;border-bottom:1px solid #2a2a4a}}
#stats-panel span{{color:#aaf}}
#detail-panel{{flex:1;overflow-y:auto;padding:12px}}
#detail-panel h3{{color:#7ecfff;font-size:14px;margin-bottom:8px}}
.detail-section{{background:#1a1a30;border-radius:8px;padding:10px;margin-bottom:8px;font-size:12px;line-height:1.6}}
.detail-section .label{{color:#888;min-width:70px;display:inline-block}}
.detail-section .value{{color:#ddd}}
#graph-area{{flex:1;position:relative}}
svg{{width:100%;height:100%}}
.node-label{{font-size:10px;fill:#ccc;pointer-events:none;text-anchor:middle}}
.edge-line{{stroke:#333;stroke-opacity:.4}}
.tooltip{{position:absolute;background:#1e1e35;border:1px solid #4a4a7a;border-radius:6px;padding:8px 12px;font-size:12px;pointer-events:none;display:none;z-index:100;max-width:300px;color:#ddd}}
#legend{{position:absolute;bottom:16px;right:16px;background:rgba(22,22,37,.9);border:1px solid #2a2a4a;border-radius:8px;padding:12px;font-size:11px}}
.legend-item{{display:flex;align-items:center;gap:6px;margin:3px 0}}
.legend-dot{{width:10px;height:10px;border-radius:50%}}
#help-text{{position:absolute;top:12px;left:50%;transform:translateX(-50%);background:rgba(22,22,37,.85);border:1px solid #3a3a5a;border-radius:8px;padding:8px 16px;font-size:12px;color:#aaa}}
</style>
</head>
<body>
<div id="app">
<div id="sidebar">
 <h2>🏗️ 건설하자 Knowledge Graph</h2>
 <div id="search-box"><input type="text" id="searchInput" placeholder="프로젝트/노드 검색..."></div>
 <div id="filters"></div>
 <div id="stats-panel"></div>
 <div id="detail-panel"><div class="detail-section" style="color:#888;text-align:center;padding:30px">노드를 클릭하면 상세정보가 표시됩니다</div></div>
</div>
<div id="graph-area">
 <svg id="svg"></svg>
 <div class="tooltip" id="tooltip"></div>
 <div id="legend"></div>
 <div id="help-text">🖱️ 클릭: 상세보기 | 드래그: 노드 이동 | 스크롤: 확대/축소 | 더블클릭: 프로젝트 하자 확장</div>
</div>
</div>
<script>
const rawNodes = {nodes_json};
const rawEdges = {edges_json};
const projectDetails = {details_json};
const kgStats = {stats_json};

const NODE_TYPES = {{
 Project:         {{color:'#4A90D9',label:'프로젝트',radius:14}},
 Court:           {{color:'#9B59B6',label:'법원',radius:18}},
 WorkClass:       {{color:'#2ECC71',label:'공종분류',radius:20}},
 WorkTypeStandard:{{color:'#27AE60',label:'공사유형',radius:16}},
 DefectType:      {{color:'#F39C12',label:'하자유형',radius:16}},
 WarrantyYear:    {{color:'#1ABC9C',label:'하자담보',radius:16}},
 LocationSpace:   {{color:'#3498DB',label:'위치',radius:16}},
 ContractorGroup: {{color:'#E74C3C',label:'시공사',radius:12}},
 JudgmentResult:  {{color:'#95A5A6',label:'판결결과',radius:18}},
 Party:           {{color:'#E67E22',label:'당사자',radius:8}},
 DefectItem:      {{color:'#E74C3C',label:'하자항목',radius:5}}
}};

// Active filter types
const activeTypes = new Set(Object.keys(NODE_TYPES));
activeTypes.delete('Party');
activeTypes.delete('DefectItem');

// Build filters
const filtersDiv = document.getElementById('filters');
Object.entries(NODE_TYPES).forEach(([type, cfg]) => {{
 if(type==='Party'||type==='DefectItem') return;
 const btn = document.createElement('button');
 btn.className = 'filter-btn active';
 btn.style.setProperty('--fc', cfg.color);
 btn.textContent = cfg.label;
 btn.dataset.type = type;
 btn.onclick = () => {{
   btn.classList.toggle('active');
   if(activeTypes.has(type)) activeTypes.delete(type); else activeTypes.add(type);
   updateGraph();
 }};
 filtersDiv.appendChild(btn);
}});

// Stats
const sp = document.getElementById('stats-panel');
sp.innerHTML = `전체: <span>${{kgStats.total_nodes.toLocaleString()}} 노드</span>, <span>${{kgStats.total_edges.toLocaleString()}} 엣지</span><br>Overview: <span>${{rawNodes.length}} 노드</span>, <span>${{rawEdges.length}} 엣지</span>`;

// Legend
const legend = document.getElementById('legend');
legend.innerHTML = Object.entries(NODE_TYPES).filter(([t])=>t!=='Party'&&t!=='DefectItem').map(([t,c])=>`<div class="legend-item"><div class="legend-dot" style="background:${{c.color}}"></div>${{c.label}} (${{kgStats.node_types[t]||0}})</div>`).join('');

// SVG Setup
const svg = d3.select('#svg');
const width = document.getElementById('graph-area').clientWidth;
const height = document.getElementById('graph-area').clientHeight;
const g = svg.append('g');

svg.call(d3.zoom().scaleExtent([0.1,8]).on('zoom', e => g.attr('transform', e.transform)));

const tooltip = document.getElementById('tooltip');
const detailPanel = document.getElementById('detail-panel');

// Simulation
let simulation, linkSel, nodeSel, labelSel;
let currentNodes = [], currentEdges = [];

function updateGraph() {{
 const visTypes = activeTypes;
 currentNodes = rawNodes.filter(n => visTypes.has(n.type));
 const nodeIds = new Set(currentNodes.map(n=>n.id));
 currentEdges = rawEdges.filter(e => nodeIds.has(e.source?.id||e.source) && nodeIds.has(e.target?.id||e.target));

 // Search filter
 const q = document.getElementById('searchInput').value.trim().toLowerCase();
 if(q) {{
   const matchIds = new Set();
   currentNodes.forEach(n => {{ if(n.label.toLowerCase().includes(q)||n.id.toLowerCase().includes(q)) matchIds.add(n.id); }});
   // Include neighbors
   currentEdges.forEach(e => {{
     const s = e.source?.id||e.source, t = e.target?.id||e.target;
     if(matchIds.has(s)) matchIds.add(t);
     if(matchIds.has(t)) matchIds.add(s);
   }});
   currentNodes = currentNodes.filter(n => matchIds.has(n.id));
   const fids = new Set(currentNodes.map(n=>n.id));
   currentEdges = currentEdges.filter(e => fids.has(e.source?.id||e.source) && fids.has(e.target?.id||e.target));
 }}

 render();
}}

function render() {{
 g.selectAll('*').remove();
 if(!currentNodes.length) return;

 const edgeData = currentEdges.map(e => ({{source: e.source?.id||e.source, target: e.target?.id||e.target, type: e.type, weight: e.weight||1}}));

 simulation = d3.forceSimulation(currentNodes)
   .force('link', d3.forceLink(edgeData).id(d=>d.id).distance(d => d.type==='TRIED_AT'?120:80).strength(d => d.type==='AGGREGATED'?0.1:0.3))
   .force('charge', d3.forceManyBody().strength(-200).distanceMax(400))
   .force('center', d3.forceCenter(width/2, height/2))
   .force('collision', d3.forceCollide().radius(d => (d.radius||10)+4))
   .alphaDecay(0.02);

 linkSel = g.append('g').selectAll('line').data(edgeData).join('line')
   .attr('class','edge-line')
   .attr('stroke-width', d => Math.min(1 + (d.weight||1)*0.15, 4));

 nodeSel = g.append('g').selectAll('circle').data(currentNodes).join('circle')
   .attr('r', d => d.radius||10)
   .attr('fill', d => d.color)
   .attr('stroke', '#222')
   .attr('stroke-width', 1.5)
   .style('cursor','pointer')
   .call(d3.drag().on('start', dragStart).on('drag', dragging).on('end', dragEnd))
   .on('mouseover', (ev,d) => {{
     tooltip.style.display='block';
     tooltip.innerHTML=`<b>${{d.label}}</b><br><span style="color:${{d.color}}">${{NODE_TYPES[d.type]?.label||d.type}}</span>`;
   }})
   .on('mousemove', ev => {{
     tooltip.style.left=(ev.pageX+12)+'px';
     tooltip.style.top=(ev.pageY-20)+'px';
   }})
   .on('mouseout', () => tooltip.style.display='none')
   .on('click', (ev,d) => showDetail(d));

 labelSel = g.append('g').selectAll('text').data(currentNodes.filter(d=>d.type!=='DefectItem'&&d.type!=='Party')).join('text')
   .attr('class','node-label')
   .attr('dy', d => (d.radius||10)+12)
   .text(d => d.label.length>15 ? d.label.slice(0,15)+'…' : d.label);

 simulation.on('tick', () => {{
   linkSel.attr('x1',d=>d.source.x).attr('y1',d=>d.source.y).attr('x2',d=>d.target.x).attr('y2',d=>d.target.y);
   nodeSel.attr('cx',d=>d.x).attr('cy',d=>d.y);
   labelSel.attr('x',d=>d.x).attr('y',d=>d.y);
 }});
}}

function dragStart(ev,d){{ if(!ev.active) simulation.alphaTarget(0.3).restart(); d.fx=d.x; d.fy=d.y; }}
function dragging(ev,d){{ d.fx=ev.x; d.fy=ev.y; }}
function dragEnd(ev,d){{ if(!ev.active) simulation.alphaTarget(0); d.fx=null; d.fy=null; }}

function showDetail(d) {{
 // Highlight
 nodeSel.attr('opacity', n => {{
   if(n.id===d.id) return 1;
   const connected = currentEdges.some(e => {{
     const s=e.source?.id||e.source, t=e.target?.id||e.target;
     return (s===d.id&&t===n.id)||(t===d.id&&s===n.id);
   }});
   return connected ? 0.9 : 0.15;
 }});
 linkSel.attr('stroke-opacity', e => {{
   const s=e.source?.id||e.source, t=e.target?.id||e.target;
   return (s===d.id||t===d.id) ? 0.8 : 0.05;
 }});

 let html = `<h3 style="color:${{d.color}}">${{NODE_TYPES[d.type]?.label||d.type}}</h3>`;
 html += `<div class="detail-section"><span class="label">ID:</span> <span class="value">${{d.id}}</span><br>`;
 html += `<span class="label">이름:</span> <span class="value">${{d.label}}</span></div>`;

 if(d.type==='Project') {{
   const det = projectDetails[d.id];
   if(det) {{
     const p = det.project;
     html += `<div class="detail-section">`;
     html += `<b style="color:#7ecfff">📋 사건 정보</b><br>`;
     html += `<span class="label">사건번호:</span> <span class="value">${{p.case_no||'-'}}</span><br>`;
     html += `<span class="label">법원:</span> <span class="value">${{p.court_name||'-'}}</span><br>`;
     html += `<span class="label">판결일:</span> <span class="value">${{p.judgment_date||'-'}}</span><br>`;
     html += `<span class="label">소재지:</span> <span class="value">${{p.location||'-'}}</span><br>`;
     html += `<span class="label">세대수:</span> <span class="value">${{p.total_units||'-'}}</span><br>`;
     html += `<span class="label">동수:</span> <span class="value">${{p.total_buildings||'-'}}</span></div>`;

     if(det.parties && det.parties.length) {{
       html += `<div class="detail-section"><b style="color:#E67E22">👥 당사자 (${{det.parties.length}})</b><br>`;
       det.parties.forEach(pt => {{
         const role = pt.party_role||'';
         const ratio = pt.liability_ratio ? ` (${{(pt.liability_ratio*100).toFixed(0)}}%)` : '';
         html += `• ${{pt.party_name}} <span style="color:#888">[${{role}}${{ratio}}]</span><br>`;
       }});
       html += `</div>`;
     }}

     html += `<div class="detail-section"><b style="color:#E74C3C">🔍 하자항목:</b> <span class="value">${{det.defect_count}}건</span></div>`;

     if(det.liability && det.liability.length) {{
       html += `<div class="detail-section"><b style="color:#F39C12">💰 배상 책임</b><br>`;
       det.liability.forEach(lb => {{
         const amt = lb.final_liability_amount ? (lb.final_liability_amount/10000).toLocaleString()+'만원' : '-';
         html += `• ${{lb.responsible_party}} → <span style="color:#ffd700">${{amt}}</span><br>`;
       }});
       html += `</div>`;
     }}
   }}
 }} else {{
   // Count connections
   const conns = currentEdges.filter(e => (e.source?.id||e.source)===d.id||(e.target?.id||e.target)===d.id);
   html += `<div class="detail-section"><span class="label">연결:</span> <span class="value">${{conns.length}}개 엣지</span></div>`;
   // List connected projects
   const connProjects = [];
   conns.forEach(e => {{
     const other = (e.source?.id||e.source)===d.id ? (e.target?.id||e.target) : (e.source?.id||e.source);
     const otherNode = currentNodes.find(n=>n.id===other);
     if(otherNode && otherNode.type==='Project') connProjects.push(otherNode);
   }});
   if(connProjects.length) {{
     html += `<div class="detail-section"><b style="color:#4A90D9">📁 연결 프로젝트 (${{connProjects.length}})</b><br>`;
     connProjects.slice(0,20).forEach(p => html += `• ${{p.label}}<br>`);
     if(connProjects.length>20) html += `<span style="color:#888">... 외 ${{connProjects.length-20}}건</span>`;
     html += `</div>`;
   }}
   // Extra attrs
   const extras = Object.entries(d).filter(([k])=>!['id','type','label','color','radius','symbol','x','y','vx','vy','fx','fy','index'].includes(k));
   if(extras.length) {{
     html += `<div class="detail-section"><b>속성</b><br>`;
     extras.forEach(([k,v]) => {{ if(v) html += `<span class="label">${{k}}:</span> <span class="value">${{v}}</span><br>`; }});
     html += `</div>`;
   }}
 }}
 detailPanel.innerHTML = html;
}}

// Reset highlight on svg click
svg.on('click', (ev) => {{
 if(ev.target.tagName==='svg'||ev.target.tagName==='SVG') {{
   nodeSel?.attr('opacity',1);
   linkSel?.attr('stroke-opacity',0.4);
 }}
}});

// Search
document.getElementById('searchInput').addEventListener('input', () => {{ setTimeout(updateGraph, 200); }});

// Init
updateGraph();
</script>
</body>
</html>''';

with open(OUT_PATH, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"✅ {OUT_PATH}")
print(f"   Size: {os.path.getsize(OUT_PATH):,} bytes")
print("   브라우저에서 열어주세요!")
