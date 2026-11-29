import { useState } from 'react';
import { Bot, Building2, Coffee, Crown, Users, Workflow } from 'lucide-react';

const floors = [
  {n:'10º',name:'Diretoria',lead:'Alfred · Diretor-geral',agents:['Alfred'],color:'gold'},
  {n:'9º',name:'Planejamento',lead:'Solicitações e pendências',agents:['Agente de Planejamento','Agente de Controle'],color:'blue'},
  {n:'8º',name:'Geradores e luminárias',lead:'Tecnogera',agents:['Agente de Energia'],color:'green'},
  {n:'7º',name:'Containers',lead:'Canadá',agents:['Agente de Containers'],color:'blue'},
  {n:'6º',name:'Tendas',lead:'Tópicos',agents:['Agente de Tendas'],color:'green'},
  {n:'5º',name:'Andaimes',lead:'Top Andaimes',agents:['Agente de Andaimes'],color:'blue'},
  {n:'4º',name:'Banheiros',lead:'Liderban',agents:['Agente de Banheiros'],color:'green'},
  {n:'3º',name:'Munck e guindastes',lead:'Real Guindaste',agents:['Agente de Içamento'],color:'blue'},
  {n:'2º',name:'Convivência',lead:'Descanso e integração',agents:['Área de convivência'],color:'purple'},
  {n:'1º',name:'Apoio e reuniões',lead:'Serviços internos',agents:['Sala de reuniões'],color:'purple'},
  {n:'T',name:'Recepção',lead:'Controle de acesso',agents:['Recepção digital'],color:'purple'}
];

export default function AgentEnvironment(){
 const [selected,setSelected]=useState(0);
 const floor=floors[selected];
 return <section className="agent-environment">
  <div className="agent-env-heading"><div><span className="eyebrow">SEDE DIGITAL · VISÃO ORGANIZACIONAL</span><h2>Ambiente SKY HUB</h2><p>Estrutura dos setores e distribuição planejada dos agentes.</p></div><span className="state-pill pending">Ambiente em implantação</span></div>
  <div className="agent-env-notice"><Bot size={18}/> Esta é a estrutura visual inicial. Os agentes ainda não executam tarefas nem se movimentam em tempo real. A ativação depende do backend, das permissões e dos testes.</div>
  <div className="agent-building">
   <div className="building-top"><Building2/><div><b>SKY HUB OFFICE</b><small>Edifício corporativo digital</small></div><span>11 SETORES</span></div>
   <div className="building-body"><div className="floor-list">{floors.map((f,i)=><button key={f.n} onClick={()=>setSelected(i)} className={'building-floor '+(selected===i?'chosen':'')}><span className="floor-number">{f.n}</span><span className="floor-info"><b>{f.name}</b><small>{f.lead}</small></span><span className="floor-agent-count">{f.agents.length} {f.agents.length===1?'área':'áreas'}</span></button>)}</div>
    <div className="floor-detail"><div className="floor-detail-top"><span className="floor-number large">{floor.n}</span><div><span className="eyebrow">SETOR SELECIONADO</span><h3>{floor.name}</h3><p>{floor.lead}</p></div></div><div className="room-scene"><div className="room-label">ÁREA DE TRABALHO</div><div className="room-furniture"><div className="desk"><Crown/><span>{floor.name==='Diretoria'?'Mesa da diretoria':'Estações de trabalho'}</span></div><div className="meeting-table"><Users/><span>Reunião</span></div><div className="lounge"><Coffee/><span>Convivência</span></div></div><div className="room-agents">{floor.agents.map(a=><div className="agent-token" key={a}><span className="agent-avatar"><Bot/></span><span><b>{a}</b><small>Planejado · aguardando ativação</small></span></div>)}</div></div><div className="floor-detail-foot"><Workflow size={16}/> Nenhuma atividade fictícia será apresentada como trabalho real.</div></div>
   </div>
  </div>
 </section>
}