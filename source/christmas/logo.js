window.logoSVG=(col='#F2EBD9',idp='L')=>{const cx=374.5,cy=380,rt=242,rb=282;
return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 750 750" style="width:100%;height:100%;display:block;overflow:visible">
<defs><path id="${idp}t" d="M${cx-rt},${cy} A${rt},${rt} 0 0 1 ${cx+rt},${cy}"/><path id="${idp}b" d="M${cx-rb},${cy} A${rb},${rb} 0 0 0 ${cx+rb},${cy}"/></defs>
<circle cx="${cx}" cy="${cy}" r="334" fill="none" stroke="${col}" stroke-width="10"/>
<circle cx="${cx-334}" cy="${cy}" r="9" fill="${col}"/><circle cx="${cx+334}" cy="${cy}" r="9" fill="${col}"/>
<path fill="${col}" fill-rule="evenodd" d="${TREE}"/>
<text fill="${col}" style="font-family:'Cormorant Garamond';font-weight:700;font-size:62px;letter-spacing:1px"><textPath href="#${idp}t" startOffset="50%" text-anchor="middle">BODYSHAPE WELLNESS</textPath></text>
<text fill="${col}" style="font-family:'Cormorant Garamond';font-weight:700;font-size:60px;letter-spacing:3px"><textPath href="#${idp}b" startOffset="50%" text-anchor="middle">BY FRESH FADES</textPath></text>
</svg>`;};
