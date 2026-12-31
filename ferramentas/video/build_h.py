s=open('stage.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('t<20?400-e(t,9.2,10.6)*180:400','t<20?110-e(t,9.2,10.6)*60:190')
r('at 470px 470px','at 580px 390px')
r("show('tB',op(t,4.4,FIM))","show('tB',op(t,4.4,10.95))")
r("op(t,FIM-.4,17.2)","op(t,FIM-.4,16.95)")
r("op(t,16.8,23.2)","op(t,16.92,22.9)")
r("op(t,22.8,28.2)","op(t,22.87,28.15)")
r("show('tF',op(t,28,34.9))","show('tF',op(t,28.1,34.9))")
css='''
#cnm:empty{display:none}.cn>svg{bottom:-28px}
.tree,.tree+.tm.praia,.tree~.tm.praia{display:none!important}
html,body{width:960px;height:540px}
.t{left:56px;right:auto;width:410px;font-size:46px}.sub{font-size:22px}
#a1,#a2{top:120px!important;font-size:60px!important}
#tB .t{top:52px!important}#tB .sub{left:56px!important;top:164px!important}
.tiles{left:56px;right:auto;width:400px;top:222px}
#S::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#07222bb0,#07222b00 58%)}
#C .t{top:60px!important}#bl{left:575px;top:135px}#bf{left:575px;right:auto;width:270px;top:249px}
.hs{left:56px;right:auto;width:360px;top:262px}
#D .t{top:46px!important;width:420px;font-size:42px}#D .sun{left:96px;top:236px;width:270px}
.rs{left:500px;right:56px;top:158px;gap:36px}.rs div{grid-template-columns:178px 1fr 80px}.rs span{white-space:nowrap}
#E .t{top:60px!important;width:360px}#rx{left:56px!important;top:300px!important;width:180px!important}#rx svg{width:180px!important;height:180px!important}
#b1{top:130px!important;right:56px!important}#b2{left:470px!important;top:236px!important}
#tF .t{top:60px!important}#chip{left:56px;top:236px}#cnm{left:56px;top:318px;font-size:25px;background:#07222bd9;border-radius:26px;padding:10px 20px}
#fimt{left:56px;right:auto;top:110px;text-align:left}#fims{left:58px;right:auto;top:228px;text-align:left}#fimn{left:58px;right:auto;top:326px;text-align:left;color:#d5e8e4;font-size:18px}
</style><body>'''
r('</style><body>',css)
open('h/stage.html','w').write(s)
