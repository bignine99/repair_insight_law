"""D3.js KG 시각화 v2 - 대시보드형 (프로젝트 단위 탐색)"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

BASE = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
DATA_PATH = os.path.join(BASE, 'graph', 'kg_d3_data.json')
OUT_PATH = os.path.join(BASE, 'graph', 'kg_interactive.html')

with open(DATA_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

all_nodes = json.dumps(data['all_nodes'], ensure_ascii=False)
all_edges = json.dumps(data['all_edges'], ensure_ascii=False)
details = json.dumps(data['project_details'], ensure_ascii=False)
stats = json.dumps(data['stats'], ensure_ascii=False)

html = '''<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8">
<title>건설하자 Knowledge Graph Explorer</title>
<script src="https://d3js.org/d3.v7.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0d0d1a;color:#d0d0d0;font-family:'Segoe UI','Malgun Gothic',sans-serif;height:100vh;overflow:hidden}
#app{display:grid;grid-template-columns:320px 1fr 340px;height:100vh}

/* Left Panel */
#left{background:#12122a;border-right:1px solid #252550;display:flex;flex-direction:column}
#left-header{padding:14px 16px;border-bottom:1px solid #252550;text-align:center}
#left-header h1{font-size:15px;color:#7c8fff;margin-bottom:8px}
#search{width:100%;padding:8px 12px;background:#1a1a35;border:1px solid #303060;border-radius:6px;color:#fff;font-size:13px;outline:none}
#search:focus{border-color:#6c7cff}
#project-stats{padding:8px 16px;font-size:11px;color:#666;border-bottom:1px solid #252550}
#project-list{flex:1;overflow-y:auto;padding:4px 0}
.proj-item{padding:8px 16px;cursor:pointer;font-size:12px;border-left:3px solid transparent;transition:.15s}
.proj-item:hover{background:#1a1a38;border-left-color:#4a5aff}
.proj-item.active{background:#1e1e40;border-left-color:#6c8fff;color:#fff}
.proj-item .pid{color:#6c8fff;font-weight:600;margin-right:6px}
.proj-item .pname{color:#aaa}

/* Center - Graph */
#center{position:relative;background:#0a0a18;overflow:hidden}
svg{display:block}
.link{stroke-opacity:.5}
.node{cursor:pointer;transition:opacity .2s}
.node-label{font-size:11px;fill:#ccc;pointer-events:none;text-anchor:middle;font-weight:500}
#graph-title{position:absolute;top:12px;left:50%;transform:translateX(-50%);background:rgba(18,18,42,.9);border:1px solid #303060;border-radius:8px;padding:8px 20px;font-size:13px;color:#8890ff;pointer-events:none}
#graph-help{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);font-size:11px;color:#555}
#legend{position:absolute;bottom:40px;right:12px;background:rgba(18,18,42,.92);border:1px solid #252550;border-radius:8px;padding:10px 14px;font-size:10px}
.legend-row{display:flex;align-items:center;gap:6px;margin:2px 0}
.ldot{width:9px;height:9px;border-radius:50%;flex-shrink:0}

/* Right Panel */
#right{background:#12122a;border-left:1px solid #252550;display:flex;flex-direction:column;overflow-y:auto}
#right h2{padding:14px 16px;font-size:14px;color:#7c8fff;border-bottom:1px solid #252550}
#detail-content{padding:12px 16px;flex:1}
.section{background:#161635;border-radius:8px;padding:10px 12px;margin-bottom:10px;font-size:12px;line-height:1.7}
.section-title{font-weight:700;margin-bottom:4px;font-size:12px}
.lbl{color:#666;display:inline-block;min-width:60px}
.val{color:#ccc}
.highlight{color:#ffd700}
.tag{display:inline-block;padding:2px 8px;border-radius:10px;font-size:10px;margin:2px;border:1px solid}
.tag-accepted{border-color:#2ecc71;color:#2ecc71}
.tag-rejected{border-color:#e74c3c;color:#e74c3c}
.tag-partial{border-color:#f39c12;color:#f39c12}

/* Scrollbar */
::-webkit-scrollbar{width:6px}
::-webkit-scrollbar-track{background:#0d0d1a}
::-webkit-scrollbar-thumb{background:#303060;border-radius:3px}
</style></head><body>
<div id="app">

<div id="left">
 <div id="left-header">
  <h1>🏗️ 건설하자 Knowledge Graph</h1>
  <input type="text" id="search" placeholder="검색: 방수공사, 균열, 롯데건설, P050...">
 </div>
 <div id="project-stats"></div>
 <div id="project-list"></div>
</div>

<div id="center">
 <svg id="svg"></svg>
 <div id="graph-title">← 좌측에서 프로젝트를 선택하세요</div>
 <div id="hop-control" style="position:absolute;top:50px;left:50%;transform:translateX(-50%);background:rgba(18,18,42,.92);border:1px solid #303060;border-radius:8px;padding:6px 16px;display:flex;align-items:center;gap:10px;font-size:12px;z-index:10">
  <span style="color:#888">탐색 깊이:</span>
  <input type="range" id="hop-slider" min="1" max="3" value="1" style="width:80px;accent-color:#6c7cff">
  <span id="hop-label" style="color:#6c8fff;font-weight:600;min-width:45px">1-hop</span>
  <span style="color:#555">|</span>
  <span id="node-count" style="color:#888;font-size:11px"></span>
 </div>
 <div id="graph-help">드래그: 이동 | 스크롤: 확대/축소 | 노드 클릭: 상세정보</div>
 <div id="legend"></div>
</div>

<div id="right">
 <h2>📋 상세 정보</h2>
 <div id="detail-content"><div class="section" style="color:#555;text-align:center;padding:40px">프로젝트 또는 노드를 선택하세요</div></div>
</div>

</div>
<script>
const ALL_NODES = ''' + all_nodes + ''';
const ALL_EDGES = ''' + all_edges + ''';
const PROJECT_DETAILS = ''' + details + ''';
const KG_STATS = ''' + stats + ''';

const TYPE_CFG = {
 Project:{color:'#4A90D9',label:'프로젝트',r:22},
 Court:{color:'#9B59B6',label:'법원',r:18},
 Party:{color:'#E67E22',label:'당사자',r:14},
 DefectItem:{color:'#ef5350',label:'하자항목',r:10},
 WorkClass:{color:'#2ECC71',label:'공종분류',r:18},
 WorkTypeStandard:{color:'#27AE60',label:'공사유형',r:16},
 DefectType:{color:'#F39C12',label:'하자유형',r:16},
 WarrantyYear:{color:'#1ABC9C',label:'하자담보',r:16},
 LocationSpace:{color:'#3498DB',label:'위치',r:16},
 ContractorGroup:{color:'#E74C3C',label:'시공사그룹',r:15},
 JudgmentResult:{color:'#95A5A6',label:'판결결과',r:17}
};

// Build project list
const projList = document.getElementById('project-list');
const projStats = document.getElementById('project-stats');
const projectNodes = ALL_NODES.filter(n=>n.type==='Project').sort((a,b)=>a.id.localeCompare(b.id));
projStats.innerHTML = `전체 ${projectNodes.length}개 프로젝트 | ${KG_STATS.total_nodes.toLocaleString()} 노드 | ${KG_STATS.total_edges.toLocaleString()} 엣지`;

// Build search index: pid -> all searchable text
const searchIndex = {};
projectNodes.forEach(p => {
 const det = PROJECT_DETAILS[p.id];
 const texts = [p.id, det?.project?.project_name||'', det?.project?.case_no||'', det?.project?.court_name||'', det?.project?.location||''];
 // Add connected node labels
 ALL_EDGES.forEach(e => {
  let otherId = null;
  if(e.source===p.id) otherId = e.target;
  if(e.target===p.id) otherId = e.source;
  if(otherId) {
   const other = ALL_NODES.find(n=>n.id===otherId);
   if(other) texts.push(other.label||'');
  }
 });
 // Add party names, defect descriptions
 if(det?.parties) det.parties.forEach(pt => texts.push(pt.party_name||'', pt.party_role||''));
 searchIndex[p.id] = texts.join(' ').toLowerCase();
});

// Build category node index for keyword search
const categoryNodes = ALL_NODES.filter(n => n.type!=='Project' && n.type!=='DefectItem' && n.type!=='Party');

function renderProjectList(filter='') {
 projList.innerHTML = '';
 const q = filter.toLowerCase();

 // 1. Show matching category nodes first
 if(q && q.length >= 2) {
  const matchedCats = categoryNodes.filter(n => (n.label||'').toLowerCase().includes(q));
  if(matchedCats.length > 0) {
   const catDiv = document.createElement('div');
   catDiv.style.cssText = 'padding:8px 12px;border-bottom:1px solid #252550;';
   catDiv.innerHTML = '<div style="font-size:11px;color:#8890ff;margin-bottom:4px">🔍 키워드 노드</div>';
   matchedCats.forEach(cat => {
    const cfg = TYPE_CFG[cat.type]||{};
    const btn = document.createElement('div');
    btn.className = 'proj-item';
    btn.style.borderLeftColor = cfg.color||'#888';
    btn.innerHTML = `<span style="color:${cfg.color||'#888'};font-weight:600;margin-right:6px">●</span><span class="pname">${cat.label} <span style="color:#555;font-size:10px">[${cfg.label||cat.type}]</span></span>`;
    btn.onclick = () => selectKeywordNode(cat.id);
    catDiv.appendChild(btn);
   });
   projList.appendChild(catDiv);
  }
 }

 // 2. Show matching projects
 const filtered = projectNodes.filter(p => {
  if(!q) return true;
  return searchIndex[p.id]?.includes(q) || false;
 });
 const matchInfo = q ? ` (${filtered.length}건 일치)` : '';
 projStats.innerHTML = `전체 ${projectNodes.length}개 프로젝트 | ${KG_STATS.total_nodes.toLocaleString()} 노드${matchInfo}`;

 if(q && filtered.length > 0) {
  const projHeader = document.createElement('div');
  projHeader.style.cssText = 'padding:6px 12px;font-size:11px;color:#666;border-bottom:1px solid #1a1a35;';
  projHeader.textContent = `📁 관련 프로젝트 (${filtered.length})`;
  projList.appendChild(projHeader);
 }

 filtered.forEach(p => {
  const det = PROJECT_DETAILS[p.id];
  const div = document.createElement('div');
  div.className = 'proj-item';
  div.dataset.pid = p.id;
  div.innerHTML = `<span class="pid">${p.id}</span><span class="pname">${det?.project?.project_name||''}</span>`;
  div.onclick = () => selectProject(p.id);
  projList.appendChild(div);
 });
 // Auto-select keyword node if exactly 1 category match
 if(q && q.length >= 2) {
  const matchedCats = categoryNodes.filter(n => (n.label||'').toLowerCase().includes(q));
  if(matchedCats.length === 1) {
   selectKeywordNode(matchedCats[0].id);
  }
 }
}
renderProjectList();
const searchInput = document.getElementById('search');
let searchTimer = null;
searchInput.addEventListener('input', e => {
 clearTimeout(searchTimer);
 searchTimer = setTimeout(() => renderProjectList(e.target.value), 300);
});
searchInput.addEventListener('keydown', e => {
 if(e.key==='Enter') {
  const items = projList.querySelectorAll('.proj-item');
  if(items.length > 0) {
   // Check if first item is a category
   const first = items[0];
   if(first.dataset.pid) selectProject(first.dataset.pid);
   else first.click();
  }
 }
});

// Legend
const legend = document.getElementById('legend');
legend.innerHTML = Object.entries(TYPE_CFG).filter(([t])=>t!=='Project').map(([t,c])=>`<div class="legend-row"><div class="ldot" style="background:${c.color}"></div>${c.label}</div>`).join('');

// SVG - use viewport height directly
const svgW = document.getElementById('center').clientWidth || (window.innerWidth - 320 - 340);
const svgH = window.innerHeight;
const svg = d3.select('#svg').attr('width', svgW).attr('height', svgH).attr('viewBox', `0 0 ${svgW} ${svgH}`);
const g = svg.append('g');
const zoomBehavior = d3.zoom().scaleExtent([0.2,5]).on('zoom', e => g.attr('transform', e.transform));
svg.call(zoomBehavior);

function getGraphSize() {
 return { w: svgW, h: svgH };
}

let simulation = null;
let currentCenterNodeId = null;

// Build adjacency list for fast N-hop traversal
const adjList = {};
ALL_NODES.forEach(n => adjList[n.id] = []);
ALL_EDGES.forEach(e => {
 if(!adjList[e.source]) adjList[e.source] = [];
 if(!adjList[e.target]) adjList[e.target] = [];
 adjList[e.source].push({neighbor: e.target, edge: e});
 adjList[e.target].push({neighbor: e.source, edge: e});
});

function collectNHop(centerId, maxHop) {
 const nodeIds = new Set([centerId]);
 const subEdges = [];
 const edgeSet = new Set();
 let frontier = new Set([centerId]);

 for(let hop = 0; hop < maxHop; hop++) {
  const nextFrontier = new Set();
  frontier.forEach(nid => {
   (adjList[nid]||[]).forEach(({neighbor, edge}) => {
    const eKey = edge.source + '>' + edge.target;
    if(!edgeSet.has(eKey)) {
     edgeSet.add(eKey);
     subEdges.push({...edge});
    }
    if(!nodeIds.has(neighbor)) {
     nodeIds.add(neighbor);
     nextFrontier.add(neighbor);
    }
   });
  });
  frontier = nextFrontier;
  if(frontier.size === 0) break;
 }
 return {nodeIds, subEdges};
}

function expandFromNode(nodeId, hopDepth) {
 const centerNode = ALL_NODES.find(n => n.id===nodeId);
 if(!centerNode) return;
 currentCenterNodeId = nodeId;
 const cfg = TYPE_CFG[centerNode.type]||{};
 const isProject = centerNode.type==='Project';

 // Update title
 if(isProject) {
  document.querySelectorAll('.proj-item').forEach(el => el.classList.toggle('active', el.dataset.pid===nodeId));
  document.getElementById('graph-title').textContent = nodeId + ': ' + (PROJECT_DETAILS[nodeId]?.project?.project_name||'');
 } else {
  document.querySelectorAll('.proj-item').forEach(el => el.classList.remove('active'));
  document.getElementById('graph-title').textContent = '🔍 ' + centerNode.label + ' [' + (cfg.label||centerNode.type) + ']';
 }

 // Collect N-hop subgraph
 const {nodeIds, subEdges} = collectNHop(nodeId, hopDepth);
 const subNodes = ALL_NODES.filter(n => nodeIds.has(n.id)).map(n => ({...n}));

 // Update hop counter
 document.getElementById('node-count').textContent = subNodes.length + ' nodes / ' + subEdges.length + ' edges';

 // Radial layout
 const {w, h} = getGraphSize();
 const cx = w/2, cy = h/2;
 const typeOrder = ['Court','ContractorGroup','Party','WorkClass','WorkTypeStandard','DefectType','WarrantyYear','LocationSpace','JudgmentResult','DefectItem','Project'];
 const typeGroups = {};
 subNodes.forEach(n => {
  if(!typeGroups[n.type]) typeGroups[n.type]=[];
  typeGroups[n.type].push(n);
 });

 subNodes.forEach(n => {
  if(n.id===nodeId) { n.x=cx; n.y=cy; n.fx=cx; n.fy=cy; return; }
  const ti = typeOrder.indexOf(n.type);
  const group = typeGroups[n.type]||[];
  const gi = group.indexOf(n);
  const hopDist = bfsDistance(nodeId, n.id, nodeIds);
  const baseR = Math.min(w,h) * (0.12 + hopDist * 0.13);
  const angle = ((ti + gi*0.3)/typeOrder.length)*2*Math.PI - Math.PI/2;
  n.x = cx + baseR * Math.cos(angle) + (Math.random()-0.5)*30;
  n.y = cy + baseR * Math.sin(angle) + (Math.random()-0.5)*30;
 });

 svg.transition().duration(300).call(zoomBehavior.transform, d3.zoomIdentity);
 renderGraph(subNodes, subEdges, nodeId);

 // Show detail
 if(isProject) showProjectDetail(nodeId);
 else showKeywordDetail(centerNode, nodeIds, subNodes);
}

function bfsDistance(startId, targetId, validNodes) {
 if(startId===targetId) return 0;
 const visited = new Set([startId]);
 let frontier = [startId];
 let dist = 0;
 while(frontier.length > 0 && dist < 10) {
  dist++;
  const next = [];
  for(const nid of frontier) {
   for(const {neighbor} of (adjList[nid]||[])) {
    if(neighbor===targetId) return dist;
    if(!visited.has(neighbor) && validNodes.has(neighbor)) {
     visited.add(neighbor);
     next.push(neighbor);
    }
   }
  }
  frontier = next;
 }
 return 3;
}

function showKeywordDetail(centerNode, nodeIds, subNodes) {
 const cfg = TYPE_CFG[centerNode.type]||{};
 const dc = document.getElementById('detail-content');
 let html = '<div class="section"><div class="section-title" style="color:' + (cfg.color||'#aaa') + '">' + (cfg.label||centerNode.type) + ': ' + centerNode.label + '</div>';
 html += '<span class="lbl">ID</span> <span class="val">' + centerNode.id + '</span></div>';

 const connProjects = subNodes.filter(n => n.type==='Project');
 if(connProjects.length) {
  html += '<div class="section"><div class="section-title" style="color:#4A90D9">📁 관련 프로젝트 (' + connProjects.length + ')</div>';
  connProjects.sort((a,b)=>a.id.localeCompare(b.id)).forEach(n => {
   const det = PROJECT_DETAILS[n.id];
   const pname = det?.project?.project_name||'';
   html += '<div style="cursor:pointer;padding:2px 0" onclick="selectProject(' + "'" + n.id + "'" + ')"><span style="color:#4A90D9">●</span> ' + n.id + ': ' + pname + '</div>';
  });
  html += '</div>';
 }

 const otherCats = subNodes.filter(n => n.type!=='Project' && n.id!==centerNode.id && n.type!=='DefectItem');
 if(otherCats.length) {
  const byType = {};
  otherCats.forEach(n => { if(!byType[n.type]) byType[n.type]=[]; byType[n.type].push(n); });
  html += '<div class="section"><div class="section-title">연결 카테고리</div>';
  Object.entries(byType).forEach(([t, nodes]) => {
   const tc = TYPE_CFG[t]||{};
   html += '<div style="margin:4px 0"><span style="color:' + (tc.color||'#888') + ';font-weight:600">' + (tc.label||t) + ' (' + nodes.length + ')</span><br>';
   nodes.slice(0,10).forEach(n => {
    const eid = n.id.replace(/'/g, String.fromCharCode(92)+String.fromCharCode(39));
    html += '<span style="color:#aaa;margin-left:8px;cursor:pointer" onclick="selectKeywordNode(' + "'" + eid + "'" + ')">• ' + n.label + '</span><br>';
   });
   if(nodes.length>10) html += '<span style="color:#555;margin-left:8px">외 ' + (nodes.length-10) + '건...</span>';
   html += '</div>';
  });
  html += '</div>';
 }
 dc.innerHTML = html;
}

// Hop slider handler
document.getElementById('hop-slider').addEventListener('input', function() {
 const v = parseInt(this.value);
 document.getElementById('hop-label').textContent = v + '-hop';
 if(currentCenterNodeId) expandFromNode(currentCenterNodeId, v);
});


function selectProject(pid) {
 currentCenterNodeId = pid;
 const hopVal = parseInt(document.getElementById('hop-slider').value);
 expandFromNode(pid, hopVal);
 showProjectDetail(pid);
 return;
}

function selectKeywordNode(nodeId) {
 currentCenterNodeId = nodeId;
 const hopVal = parseInt(document.getElementById('hop-slider').value);
 expandFromNode(nodeId, hopVal);
 return;
}

function renderGraph(nodes, edges, centerPid) {
 g.selectAll('*').remove();
 if(simulation) simulation.stop();

 const edgeData = edges.map(e => ({source:e.source, target:e.target, type:e.type}));
 const {w, h} = getGraphSize();

 simulation = d3.forceSimulation(nodes)
  .force('link', d3.forceLink(edgeData).id(d=>d.id).distance(d => {
   if(d.type==='HAS_DEFECT') return 120;
   if(d.type==='HAS_PARTY') return 100;
   return 90;
  }).strength(0.4))
  .force('charge', d3.forceManyBody().strength(d => d.id===centerPid ? -800 : -250).distanceMax(500))
  .force('center', d3.forceCenter(w/2, h/2).strength(0.1))
  .force('collision', d3.forceCollide().radius(d => (TYPE_CFG[d.type]?.r||10)+8))
  .force('x', d3.forceX(w/2).strength(0.05))
  .force('y', d3.forceY(h/2).strength(0.05))
  .alphaDecay(0.03);

 const linkSel = g.append('g').selectAll('line').data(edgeData).join('line')
  .attr('class','link')
  .attr('stroke', d => {
   const colors = {TRIED_AT:'#9B59B6',HAS_PARTY:'#E67E22',HAS_DEFECT:'#ef5350',BELONGS_TO_CLASS:'#2ECC71',WORK_TYPE:'#27AE60',DEFECT_TYPE:'#F39C12',WARRANTY_PERIOD:'#1ABC9C',LOCATED_AT:'#3498DB',JUDGED_AS:'#95A5A6',BELONGS_TO_GROUP:'#E74C3C'};
   return colors[d.type]||'#444';
  })
  .attr('stroke-width', d => d.type==='TRIED_AT'?2:1);

 const nodeSel = g.append('g').selectAll('circle').data(nodes).join('circle')
  .attr('class','node')
  .attr('r', d => TYPE_CFG[d.type]?.r||10)
  .attr('fill', d => TYPE_CFG[d.type]?.color||'#666')
  .attr('stroke', d => d.id===centerPid?'#fff':'#1a1a35')
  .attr('stroke-width', d => d.id===centerPid?3:1.5)
  .on('click', (ev,d) => {
   ev.stopPropagation();
   showNodeDetail(d, centerPid);
   // Highlight
   nodeSel.attr('opacity', n => {
    if(n.id===d.id) return 1;
    const connected = edgeData.some(e => {
     const s=e.source?.id||e.source, t=e.target?.id||e.target;
     return (s===d.id&&t===n.id)||(t===d.id&&s===n.id);
    });
    return connected?0.9:0.2;
   });
   linkSel.attr('stroke-opacity', e => {
    const s=e.source?.id||e.source, t=e.target?.id||e.target;
    return (s===d.id||t===d.id)?0.8:0.05;
   });
  })
  .call(d3.drag().on('start',(ev,d)=>{if(!ev.active)simulation.alphaTarget(0.3).restart();d.fx=d.x;d.fy=d.y;}).on('drag',(ev,d)=>{d.fx=ev.x;d.fy=ev.y;}).on('end',(ev,d)=>{if(!ev.active)simulation.alphaTarget(0);if(d.id!==centerPid){d.fx=null;d.fy=null;}}));

 const labelSel = g.append('g').selectAll('text').data(nodes.filter(d=>d.type!=='DefectItem'||nodes.length<30)).join('text')
  .attr('class','node-label')
  .attr('dy', d => (TYPE_CFG[d.type]?.r||10)+14)
  .text(d => {
   const l = d.label||d.id;
   return l.length>18 ? l.slice(0,18)+'…' : l;
  });

 simulation.on('tick', () => {
  linkSel.attr('x1',d=>d.source.x).attr('y1',d=>d.source.y).attr('x2',d=>d.target.x).attr('y2',d=>d.target.y);
  nodeSel.attr('cx',d=>d.x).attr('cy',d=>d.y);
  labelSel.attr('x',d=>d.x).attr('y',d=>d.y);
 });

 // Click empty area to reset
 svg.on('click', () => {
  nodeSel.attr('opacity',1);
  linkSel.attr('stroke-opacity',0.5);
 });
}

function showProjectDetail(pid) {
 const det = PROJECT_DETAILS[pid];
 if(!det) return;
 const p = det.project;
 const dc = document.getElementById('detail-content');
 let h = '';

 h += `<div class="section"><div class="section-title" style="color:#4A90D9">📋 사건 정보</div>`;
 h += `<span class="lbl">사건번호</span> <span class="val">${p.case_no||'-'}</span><br>`;
 h += `<span class="lbl">법원</span> <span class="val">${p.court_name||'-'}</span><br>`;
 h += `<span class="lbl">판결일</span> <span class="val">${p.judgment_date||'-'}</span><br>`;
 h += `<span class="lbl">소재지</span> <span class="val">${p.location||'-'}</span><br>`;
 h += `<span class="lbl">세대수</span> <span class="val">${p.total_units||'-'}</span><br>`;
 h += `<span class="lbl">동수</span> <span class="val">${p.total_buildings||'-'}</span></div>`;

 if(det.parties?.length) {
  h += `<div class="section"><div class="section-title" style="color:#E67E22">👥 당사자 (${det.parties.length})</div>`;
  det.parties.forEach(pt => {
   const role = pt.party_role||'';
   const ratio = pt.liability_ratio ? ` <span class="highlight">${(pt.liability_ratio*100).toFixed(0)}%</span>` : '';
   h += `• ${pt.party_name} <span style="color:#888">[${role}${ratio}]</span><br>`;
  });
  h += `</div>`;
 }

 h += `<div class="section"><div class="section-title" style="color:#ef5350">🔍 하자항목: ${det.defect_count}건</div>`;
 // Defect type summary
 const dtCounts = {};
 const jrCounts = {};
 ALL_EDGES.filter(e=>e.source===pid&&e.type==='HAS_DEFECT').forEach(e => {
  const defNode = ALL_NODES.find(n=>n.id===e.target);
  if(defNode) {
   const dt = defNode.defect_type||'기타';
   dtCounts[dt] = (dtCounts[dt]||0)+1;
  }
 });
 // Get judgment results from edges
 ALL_EDGES.filter(e=>e.type==='HAS_DEFECT'&&e.source===pid).forEach(de => {
  ALL_EDGES.filter(e=>e.type==='JUDGED_AS'&&e.source===de.target).forEach(je => {
   const jr = je.target.replace('JR:','');
   jrCounts[jr] = (jrCounts[jr]||0)+1;
  });
 });
 if(Object.keys(jrCounts).length) {
  h += '<div style="margin:4px 0">';
  Object.entries(jrCounts).forEach(([k,v]) => {
   const cls = k==='ACCEPTED'?'tag-accepted':k==='REJECTED'?'tag-rejected':'tag-partial';
   h += `<span class="tag ${cls}">${k}: ${v}</span> `;
  });
  h += '</div>';
 }
 h += `</div>`;

 if(det.liability?.length) {
  h += `<div class="section"><div class="section-title" style="color:#ffd700">💰 배상 책임</div>`;
  det.liability.forEach(lb => {
   const amt = lb.final_liability_amount ? `<span class="highlight">${(lb.final_liability_amount/10000).toLocaleString()}만원</span>` : '-';
   h += `• ${lb.responsible_party}<br>&nbsp;&nbsp;→ ${amt}<br>`;
  });
  h += `</div>`;
 }

 if(det.warranty_bonds?.length) {
  h += `<div class="section"><div class="section-title" style="color:#1ABC9C">📜 보증 (${det.warranty_bonds.length}건)</div>`;
  det.warranty_bonds.slice(0,5).forEach(wb => {
   const amt = wb.bond_amount ? `${(wb.bond_amount/10000).toLocaleString()}만원` : '-';
   h += `• ${wb.warranty_year} ${wb.issuer} → ${amt}<br>`;
  });
  if(det.warranty_bonds.length>5) h += `<span style="color:#555">외 ${det.warranty_bonds.length-5}건...</span>`;
  h += `</div>`;
 }

 dc.innerHTML = h;
}

function showNodeDetail(d, centerPid) {
 const dc = document.getElementById('detail-content');
 const cfg = TYPE_CFG[d.type]||{};
 let h = `<div class="section"><div class="section-title" style="color:${cfg.color||'#aaa'}">${cfg.label||d.type}</div>`;
 h += `<span class="lbl">ID</span> <span class="val">${d.id}</span><br>`;
 h += `<span class="lbl">이름</span> <span class="val">${d.label}</span></div>`;

 // Show extra attributes
 const skip = new Set(['id','type','label','color','radius','symbol','x','y','vx','vy','fx','fy','index']);
 const extras = Object.entries(d).filter(([k,v])=>!skip.has(k)&&v!=null&&v!=='');
 if(extras.length) {
  h += `<div class="section"><div class="section-title">속성</div>`;
  extras.forEach(([k,v]) => h += `<span class="lbl">${k}</span> <span class="val">${v}</span><br>`);
  h += `</div>`;
 }

 // Connected nodes in this subgraph
 const connected = [];
 ALL_EDGES.forEach(e => {
  if(e.source===d.id||e.target===d.id) {
   const otherId = e.source===d.id?e.target:e.source;
   const other = ALL_NODES.find(n=>n.id===otherId);
   if(other) connected.push({node:other, edge:e});
  }
 });
 if(connected.length) {
  h += `<div class="section"><div class="section-title">연결 (${connected.length}) <span style="color:#555;font-size:10px">클릭하여 탐색</span></div>`;
  connected.slice(0,20).forEach(c => {
   const oc = TYPE_CFG[c.node.type]||{};
   const eid = c.node.id.replace(/'/g, "\'");
   h += `<div style="cursor:pointer;padding:3px 4px;border-radius:4px;transition:.15s" onmouseover="this.style.background='#1e1e40'" onmouseout="this.style.background=''" onclick="selectKeywordNode('` + eid + `')"><span style="color:${oc.color||'#888'}">●</span> ${c.node.label} <span style="color:#555">[${c.edge.type}]</span></div>`;
  });
  if(connected.length>20) h += `<span style="color:#555">외 ${connected.length-20}건...</span>`;
  h += `</div>`;
 }

 // Back to project button
 h += `<div style="text-align:center;margin-top:12px"><button onclick="showProjectDetail('${centerPid}')" style="padding:6px 16px;background:#252550;border:1px solid #404080;border-radius:6px;color:#8890ff;cursor:pointer;font-size:12px">← 프로젝트 정보로 돌아가기</button></div>`;

 dc.innerHTML = h;
}

// Auto-select first project
if(projectNodes.length) selectProject(projectNodes[0].id);
</script></body></html>'''

with open(OUT_PATH, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"완료: {OUT_PATH}")
print(f"크기: {os.path.getsize(OUT_PATH):,} bytes")
