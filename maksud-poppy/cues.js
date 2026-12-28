// masa sumber narasi -> masa video
const seg=[[0,1.6],[42.0,2.3],[88.2,2.9]];
const T=s=>{let o=seg[0][1];for(const[a,b]of seg)if(s>=a)o=b;return s+o};
const DUR=102.8;if(typeof module!='undefined')module.exports={T,DUR,seg};
