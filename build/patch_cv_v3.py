import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

# Preview = a true A4 page (794x1123 CSS px), scaled down to fit the screen, matching the PDF.
CSS = r'''/* preview: real A4 page scaled to the screen, same proportions as the PDF */
.pgwrap{position:relative;margin-top:16px;overflow:hidden;border:1px solid #dde4f1;border-radius:6px;background:#fff;box-shadow:0 2px 10px rgba(15,61,140,.12)}
.pglabel{font-size:13px;color:#55627e;margin:14px 0 0;text-align:center}
.cv{position:absolute;top:0;left:0;width:794px;height:1123px;background:#fff;overflow:hidden;-webkit-transform-origin:0 0;transform-origin:0 0;font-family:Helvetica,Arial,sans-serif;color:#1d2433;line-height:1.32}
.cv .sd{position:absolute;top:0;left:0;bottom:0;width:265px;background:#0f3d8c;color:#dee8ff;padding:45px 34px 20px;font-size:12.4px}
.cv .mn{position:absolute;top:0;left:265px;right:0;padding:42px 42px 20px 34px;font-size:13.3px}
.cv .ph{display:block;width:144px;height:189px;margin:0 0 18px 23px;border:4px solid #fff;background:#fff;object-fit:cover}
.cv h4{color:#fff;font-size:14px;margin:14px 0 6px;border-bottom:1px solid #5a7dbe;padding-bottom:3px;text-transform:uppercase}
.cv h5{color:#0f3d8c;font-size:16px;margin:16px 0 6px;border-bottom:1.5px solid #d2dcee;padding-bottom:3px;text-transform:uppercase}
.cv .nm{font-size:32px;font-weight:bold;color:#0f3d8c;line-height:1.15}
.cv .ti{color:#16a079;font-weight:bold;font-size:16.7px;margin-top:6px}
.cv p{margin:0 0 3px}
.cv ul{margin:0;padding-left:16px}
.cv li{margin:0 0 1px}
.cv .gr{color:#6e7891;font-size:12.4px}
.cv .e{margin-bottom:8px}
.cv b{font-size:14px}
.empty{color:#6b768f;text-align:center;padding:20px}
@media print{
 @page{size:A4;margin:0}
 body{background:#fff;padding:0}
 .noprint,.header,.status,.pglabel{display:none!important}
 .wrap{max-width:none;padding:0}
 .pgwrap{margin:0;border:0;border-radius:0;box-shadow:none;width:210mm!important;height:297mm!important}
 .cv{-webkit-transform:scale(1)!important;transform:none!important;width:210mm;height:297mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
'''
a = s.index('/* preview (also used for printing) */')
b = s.index('</style>')
s = s[:a] + CSS + s[b:]

def rep(x, y):
    global s
    assert s.count(x) == 1, x[:70]
    s = s.replace(x, y)

rep('''$("preview").innerHTML='<div class="cv"><div class="sd">'+s+'</div><div class="mn">'+n+'</div></div>'}''',
    '''$("preview").innerHTML='<p class="pglabel">Aperçu de la page A4 (comme le PDF) — شكل الصفحة بحال الـPDF</p><div class="pgwrap" id="pgwrap"><div class="cv" id="cvpage"><div class="sd">'+s+'</div><div class="mn">'+n+'</div></div></div>';fit()}
function fit(){var w=$("pgwrap"),c=$("cvpage");if(!w||!c)return;var k=w.clientWidth/794;if(!k)return;
 c.style.webkitTransform="scale("+k+")";c.style.transform="scale("+k+")";w.style.height=Math.round(1123*k)+"px"}
var fitT;window.addEventListener("resize",function(){clearTimeout(fitT);fitT=setTimeout(fit,150)});
window.addEventListener("orientationchange",function(){setTimeout(fit,300)});''')
# empty state keeps simple box
rep('''$("preview").innerHTML='<div class="cv"><div class="empty" style="width:100%">''',
    '''$("preview").innerHTML='<div class="pgwrap"><div class="empty">''')
open(p, 'w', encoding='utf-8').write(s)
print('patched')
