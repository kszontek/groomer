# sprawdzian liniowosci: prawdziwy wypiek salonu z pomalowanymi scianami / podloga kontra przewidywanie z barwa_*.npy.  -- salon L  -> rzad bledu
_t=open('D:/gra/groomer_prace/A/blender/wypiek_b.py',encoding='utf8').read(); exec(_t[:_t.index('t=time.time(); a=piecz()')])
a=np.load(A_+'lm/%s_sondy.npy'%TT) if ID=='salon' else np.load(A_+'lm/%s_sondy_%s.npy'%(TT,ID)); U=np.load(A_+'lm/barwa_%s_%s.npy'%(TT,ID)); nv=len(np.load(A_+'lm/kulka.npy')); P0=np.array([(x,y,z) for z in SZ for y in SY for x in SX]); wn=(P0[:,0]<8)&(P0[:,1]>-2.4)&(P0[:,1]<5.3)
for naz,f,kol,stary,w in(('terakota sciany',lambda n:n=='tynk',(.50,.23,.14),(.55,.475,.385),0),('butelkowa sciany',lambda n:n=='tynk',(.10,.19,.15),(.55,.475,.385),0),('dab wedzony podloga',lambda n:n=='gres',(.157,.071,.024),(.403,.334,.258),1)):
    z=czarny(f); [setattr(k,'default_value',(*kol,1)) for _,k,_,_ in z]; p=piecz(); cofnij(z); q=a+U[w]*(np.array(kol)/np.array(stary)-1); s=lambda v:v.reshape(len(P0),nv,3).mean(1)[wn]
    print('SPR',TT,naz,'przed',s(a).mean(0).round(3),'prawda',s(p).mean(0).round(3),'z gry',s(q).mean(0).round(3),'sr.blad wzgl',(np.abs(s(q)-s(p)).mean()/s(p).mean()).round(3),flush=True)
