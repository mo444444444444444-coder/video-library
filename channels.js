/* One place for channel marks. Set "mark" to a transparent PNG URL once the wordmark is final;
   cards keep the text as fallback and show the image when it loads. */
(function(){
var CH={
 nasiha:{name:"نصيحة على الماشي",mark:""},
 maalouma:{name:"معلومة على الماشي",mark:""},
 religious:{name:"السلسلة الدينية",mark:""},
 cartoon:{name:"قناة الكرتون زمان",mark:""}
};
document.querySelectorAll('.chan[data-ch]').forEach(function(el){
 var c=CH[el.getAttribute('data-ch')]; if(!c||!c.mark) return;
 var im=new Image(); im.alt=c.name;
 im.onload=function(){el.textContent='';el.appendChild(im);el.classList.add('has-mark')};
 im.src=c.mark;
});
})();
