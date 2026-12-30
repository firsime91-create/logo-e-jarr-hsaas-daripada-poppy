// masa sumber narasi -> masa video
const seg=[[0,1.6],[42.0,2.3],[88.2,53.4]];
const T=s=>{if(s>=1000)return s-1000;let o=seg[0][1];for(const[a,b]of seg)if(s>=a)o=b;return s+o};
const DUR=157.5;if(typeof module!='undefined')module.exports={T,DUR,seg};
