const React=require('react'),RDS=require('react-dom/server'),sharp=require('sharp'),fa=require('react-icons/fa');
const names=process.argv.slice(2);
(async()=>{for(const spec of names){const [n,color]=spec.split(':');const C=fa[n];if(!C){console.log('missing',n);continue}
const svg=RDS.renderToStaticMarkup(React.createElement(C,{size:256,color:'#'+color}));
await sharp(Buffer.from(svg)).resize(256,256).png().toFile(`${n}_${color}.png`)}console.log('ok')})();
