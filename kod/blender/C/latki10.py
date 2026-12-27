exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie.py',("    F_['w']=wagi_f(F_['v']); wygladz","""    if not D.get('bez_sym'):                            # ubranie pod fartuchem lekko cofniete, zeby nie przebijalo w ruchu
        FB=bvh(F_)
        for _,n_,m_ in ubr:
            if n_ not in('gora','dol'): continue
            N_=normalne(m_['v'],m_['f']); c_=np.zeros(len(m_['v']),np.float32)
            for i,(p,q) in enumerate(zip(m_['v'],N_)):
                h=FB.ray_cast(Vector(p-q*.004),Vector(q),.075)
                if h[0]: c_[i]=1
            mt_=dict(v=m_['v'],f=m_['f'],c=np.repeat(c_[:,None],3,1)); wygladz(mt_,5,.6,True,'c'); m_['v']=m_['v']-N_*(gl(.35,1.,mt_['c'][:,0])*np.where(m_['v'][:,2]<zp,.0095,.004))[:,None]
    F_['w']=wagi_f(F_['v']); wygladz"""))
