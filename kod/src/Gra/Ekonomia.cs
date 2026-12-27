// Ekonomia salonu: gatunki, klienci, zyczenia, porady, ceny, opinie, zaopatrzenie, ulepszenia, kandydatki na asystentke, stan gry
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public sealed class Gatunek{ public string Id,En,Pl,Typ; public float R,W,N; public int[] Tr=Array.Empty<int>(); public bool Kol,BezK,Podszerstek; public string[] Im; public string Naz=>U.En?En:Pl; }
public sealed class Osoba{ public string Id,Im; public bool M; }
public sealed class Ulepszenie{ public string Id,En,Pl,OpEn,OpPl; public int C; public bool Wystroj; public string Naz=>U.En?En:Pl; public string Op=>U.En?OpEn:OpPl; }
public sealed class Kandydatka{ public string Id,Im,En,Pl; public int Stawka; public float Tempo,Dokl,Spokoj,Kondycja; public string Op=>U.En?En:Pl; }
/// Zlecenie: kto, z kim, czego chce. Zapisywane w rezerwacjach i kartach.
public sealed class Zlecenie{
	public int Nr,Mm,Cena,Godz,Dzien,Ton,Gw=13,Wizyta=1,CenaBaz; public string Typ,Gat,Imie,Kto,Im,Blad; public bool M,Byl,Poczeka,Doradzone,ZlaRada,Targ,Stale; public List<string> Usl=new(),Cechy=new(),Znane=new(); public float Nerw=1,Hojny=1,Humor,Cierp=300;
	public string Karta=>Kto+"/"+Imie; public Gatunek G=>Ek.Gat[Gat]; public bool Ma(string u)=>Usl.Contains(u); public bool Cecha(string c)=>Cechy.Contains(c);
}
public sealed class Karta{ public string Kto,Imie,Gat; public int Wizyty,Dzien,Mm; public float Ocena; public List<string> Cechy=new(),Znane=new(); public string Zdj; }
public sealed class Opinia{ public float O; public string Kto,Kid,Gat,En,Pl; public int D; public string Tx=>U.En?En:Pl; }
public sealed class StanAsyst{ public string Id; public float Zmecz,Wprawa,Nastroj=.8f; public int Dni; public List<string> Obow=new(){"klienci","kapiel","zamiatanie","porzadek","magazyn"}; }
public sealed class DzienS{ public int Nr,Kl,Odm; public float Uslugi,Nap,Zak,Media,Placa; public List<Opinia> Op=new(); public int Plan; public float Zysk=>Uslugi+Nap-Zak-Media-Placa-Ek.Czynsz; }
public sealed class Hist{ public int D; public float Zysk; public int Kl; public float Ocena; }
/// Caly zapisywany stan salonu
public sealed class Stan{
	public int W=2,Dzien=1,Etap=1,Klientow; public float Kasa=145,Czysto=100,Czas; public bool Wprow=true; public int Gw=13;
	public List<Opinia> Opinie=new(){ new(){O=4,Kto="Diane K.",Gat="mops",En="New place in the neighbourhood, friendly and clean.",Pl="Nowe miejsce w okolicy, miło i czysto."},new(){O=4,Kto="Tom R.",Gat="corgi",En="Good job on the nails. Will try the full groom next time.",Pl="Pazury zrobione dobrze. Następnym razem wezmę cały pakiet."} };
	public Dictionary<string,float> Zapas=new(){["ostrzenie"]=100}; Zapasy zp; [System.Text.Json.Serialization.JsonIgnore] public Zapasy Zp=>zp??=new(this);
	public List<Poz> Koszyk=new(); public List<Zamowienie> Zam=new(); public Dictionary<string,int> Budowy=new(); public List<string> Pokoje=new(); public Dictionary<string,string[]> Wyglad=new(),Malowanie=new(); public List<MebelS> Meble; public string Zaop; public int Klaki,Noc=1; public bool Karton0;
	public List<string> Ulep=new(); public List<Zlecenie> Rez=new(); public List<Hist> Hist=new(); public Dictionary<string,Karta> Karty=new(); public StanAsyst Asyst; public Dictionary<string,float[]> Rzeczy; public DzienS Dz=new(){Nr=1};
	public bool Ma(string u)=>Ulep.Contains(u)||Ek.UlepMebel.TryGetValue(u,out var t)&&Gra.Ja?.Rb is IRozbudowa r&&r.Meble.Any(m=>!m.Wbudowany&&t.Any(x=>m.Wzor.Typ.StartsWith(x)));
}
public static class Ek{
	static Gatunek G(string id,string en,string pl,string typ,float r,float w,float n,int[] tr,string fl,params string[] im)=>new(){Id=id,En=en,Pl=pl,Typ=typ,R=r,W=w,N=n,Tr=tr??Array.Empty<int>(),Kol=fl.Contains('k'),BezK=fl.Contains('b'),Podszerstek=fl.Contains('p'),Im=im};
	public static readonly Dictionary<string,Gatunek> Gat=new[]{
		G("doodle","Golden Doodle","Golden doodle","pies",1.25f,3,.9f,new[]{13,16,19},"k","Charlie","Biscuit","Teddy","Waffles","Honey","Winston"),
		G("buldog","French Bulldog","Buldog francuski","pies",.95f,2.2f,.9f,null,"","Gus","Pierre","Olive","Tank","Beans"),
		G("husky","Siberian Husky","Husky syberyjski","pies",1.3f,1.6f,1.3f,null,"kp","Ghost","Luna","Koda","Blizzard","Nova"),
		G("owczarek","German Shepherd","Owczarek niemiecki","pies",1.35f,1.6f,1.1f,null,"kp","Rex","Kaiser","Heidi","Bruno","Athena"),
		G("pudel","Standard Poodle","Pudel duży","pies",1.3f,2,.95f,new[]{10,13,16},"k","Coco","Bijou","Marcel","Duchess","Pepper"),
		G("corgi","Welsh Corgi","Welsh corgi","pies",1,2,.9f,null,"kp","Toast","Queenie","Pickles","Loaf","Rufus"),
		G("jamnik","Dachshund","Jamnik","pies",.8f,1.7f,1.2f,null,"","Frank","Schnitzel","Dotty","Otto","Peanut"),
		G("mops","Pug","Mops","pies",.85f,1.8f,.8f,null,"","Mochi","Hugo","Pugsley","Dumpling","Rosie"),
		G("brytyjczyk","British Shorthair","Kot brytyjski","kot",.9f,1.6f,1.2f,null,"kp","Winnie","Earl Grey","Smokey","Mabel"),
		G("mainecoon","Maine Coon","Maine coon","kot",1.15f,1.5f,1.2f,new[]{13,16},"k","Odin","Freya","Bear","Maple"),
		G("ragdoll","Ragdoll","Ragdoll","kot",1.05f,1.4f,.8f,new[]{13,16},"k","Angel","Blue","Marshmallow","Cleo"),
		G("krolik","Lop-Eared Rabbit","Królik baran","maly",.7f,1,1.3f,null,"kb","Clover","Thumper","Hazel","Nibbles"),
		G("swinka","Guinea Pig","Świnka morska","maly",.6f,.9f,1.2f,null,"kb","Popcorn","Ginger","Squeak","Truffle"),
		G("chomik","Syrian Hamster","Chomik syryjski","maly",.5f,.5f,1.2f,null,"b","Nugget","Hammy","Butter","Pip"),
		G("fretka","Domestic Ferret","Fretka domowa","maly",.7f,.8f,1.2f,null,"","Bandit","Noodle","Ziggy","Slinky"),
		G("szynszyla","Chinchilla","Szynszyla","maly",.7f,.7f,1.3f,null,"kb","Dusty","Pebble","Velvet","Misty") }.ToDictionary(g=>g.Id);
	public static readonly string[] Kolejnosc={"szczotka","kapiel","strzyzenie","uszy","pazury","perfumy"};
	public static readonly Dictionary<string,int> Usl=new(){["kapiel"]=35,["szczotka"]=25,["strzyzenie"]=55,["uszy"]=12,["pazury"]=15,["perfumy"]=8};
	public static readonly Osoba[] Klienci={ new(){Id="k1",Im="Julia Carter"},new(){Id="k2",Im="Karen Miller"},new(){Id="k3",Im="Naomi Brooks"},new(){Id="k4",Im="Gloria Reyes"},new(){Id="k5",Im="Emily Chen"},new(){Id="k6",Im="Fiona Walsh"},new(){Id="k7",Im="Marcus Reed",M=true},new(){Id="k8",Im="Walter Hughes",M=true} };
	static Ulepszenie Ul(string id,int c,string en,string oe,string pl,string op,bool w=false)=>new(){Id=id,C=c,En=en,OpEn=oe,Pl=pl,OpPl=op,Wystroj=w};
	/// Dawne ulepszenia wystroju, ktorych efekt daja teraz prawdziwe meble (poczatek nazwy typu)
	public static readonly Dictionary<string,string[]> UlepMebel=new(){["klatki2"]=new[]{"klatk"},["fotele"]=new[]{"fotel","kanapa"},["lampa_led"]=new[]{"lampa_rob","lampa_led"},["obrazy"]=new[]{"obraz"},["rosliny"]=new[]{"roslin","kwiat","palma","monstera","fikus"},["regal"]=new[]{"regal"}};
	public static readonly Ulepszenie[] Ulepszenia={
		Ul("ostrza",220,"Ceramic blades","Clippers stress pets half as much and stay sharp longer","Ceramiczne ostrza","Maszynka stresuje o połowę mniej, a ostrza dłużej trzymają"),
		Ul("szczotkaPro",90,"Pro slicker brush","Mats come out 50% faster","Szczotka pro","Kołtuny schodzą o 50% szybciej"),
		Ul("suszarka",340,"Turbo dryer","Dries 70% faster","Suszarka turbo","Suszy o 70% szybciej"),
		Ul("cisza",260,"Silent nozzle","The dryer stresses pets half as much","Cicha dysza","Suszarka stresuje o połowę mniej"),
		Ul("prysznic",300,"Hydro shower head","Wets and rinses 60% faster","Hydroprysznic","Moczy i spłukuje o 60% szybciej"),
		Ul("mata",120,"Non-slip mat","Pets lose calmness 20% slower","Mata antypoślizgowa","Spokój spada o 20% wolniej"),
		Ul("reklama",180,"Street sign","One more walk-in client a day","Szyld na ulicy","Jeden klient z ulicy dziennie więcej"),
		Ul("klatki2",420,"Two more kennels","Room for six pets","Dwie dodatkowe klatki","Miejsce dla sześciu zwierzaków",true),
		Ul("fotele",190,"Armchairs","Clients wait far more patiently","Fotele dla klientów","Klienci czekają dużo cierpliwiej",true),
		Ul("lampa_led",160,"LED work light","Easier to see what is left to cut","Lampa robocza LED","Lepiej widać, co zostało do strzyżenia",true),
		Ul("obrazy",80,"Pictures","A nicer place gets nicer tips","Obrazy na ścianę","W ładniejszym miejscu są lepsze napiwki",true),
		Ul("rosliny",70,"Plants","Clients start in a better mood","Rośliny","Klienci wchodzą w lepszym humorze",true),
		Ul("regal",130,"Storage shelf","Everything has its place","Regał na przybory","Wszystko ma swoje miejsce",true) };
	public static readonly Kandydatka[] Kandydatki={
		new(){Id="a1",Im="Lena Novak",Stawka=38,Tempo=1.25f,Dokl=.62f,Spokoj=.65f,Kondycja=.9f,En="Quick and cheerful, straight out of grooming school. Sometimes misses a spot.",Pl="Szybka i wesoła, świeżo po kursie. Czasem coś pominie."},
		new(){Id="a2",Im="Grace Adams",Stawka=52,Tempo=.85f,Dokl=.92f,Spokoj=.95f,Kondycja=.6f,En="Fifteen years with nervous dogs. Slow, precise, and pets trust her.",Pl="Piętnaście lat pracy z lękliwymi psami. Powolna, dokładna, zwierzaki jej ufają."},
		new(){Id="a3",Im="Ines Moreno",Stawka=45,Tempo=1.05f,Dokl=.78f,Spokoj=.7f,Kondycja=1.15f,En="Used to work at a horse stable. Strong, tireless, a little blunt.",Pl="Pracowała w stajni. Silna, niezmordowana, trochę szorstka w obyciu."} };
	public const float Czynsz=45;
	public static readonly string[] CechyW={"suszarka","pazury","woda","lubiwode","laskotki","lakomy","spioch","wiercik","maszynka","pieszczoch"};
	public static float Ocena(Stan s){ var o=s.Opinie.TakeLast(25).ToList(); if(o.Count==0) return 4; float a=0,b=0; for(int k=0;k<o.Count;k++){ float w=.4f+.6f*(k+1)/o.Count; a+=o[k].O*w; b+=w; } return a/b; }
	/// Ilu klientow przyjdzie dzisiaj: 3-5, przy swietnej opinii do 7
	public static int IluDzis(Stan s){ float o=Ocena(s); int n=3+(o>4?1:0)+(o>4.35f&&s.Dzien>=3?1:0)+(o>4.6f&&s.Dzien>=6?1:0)+(s.Ma("reklama")?1:0)-(o<3?1:0); if(s.Dzien==1) n=3; return Math.Clamp(n,2,7); }
	static int nr=1; public static void Nr(int n)=>nr=Math.Max(nr,n);
	public static float Baza(IEnumerable<string> usl,string gat)=>usl.Sum(u=>Usl[u])*Gat[gat].R;
	public static Zlecenie Nowe(Stan s,string typ,string gat=null,string[] usl=null,string kto=null,string imie=null,ICollection<string> zajeci=null){
		var z=new Zlecenie{Nr=nr++,Typ=typ,Godz=typ=="rezerwacja"?K.Los.Next(38,64)*15:0,Ton=K.Los.Next(4)}; Karta ka=null;
		if(gat==null&&kto==null&&s.Karty.Count>0&&K.Los.NextDouble()<.42){ var c=s.Karty.Values.Where(k=>k.Dzien<s.Dzien&&k.Ocena>=2.6f&&(zajeci==null||!zajeci.Contains(k.Kto))).ToList(); if(c.Count>0){ ka=K.Wyb(c); gat=ka.Gat; kto=ka.Kto; imie=ka.Imie; } }
		if(gat==null){ double w=Gat.Values.Sum(g=>g.W)*K.Los.NextDouble(); foreach(var g in Gat.Values){ w-=g.W; if(w<=0){ gat=g.Id; break; } } gat??="doodle"; }
		var G=Gat[gat]; if(kto==null){ var w=Klienci.Where(k=>(zajeci==null||!zajeci.Contains(k.Id))&&s.Rez.All(r=>r.Kto!=k.Id)).ToList(); kto=K.Wyb(w.Count>0?w:Klienci.ToList()).Id; }
		var o=Klienci.First(k=>k.Id==kto); z.Gat=gat; z.Kto=kto; z.Im=o.Im; z.M=o.M; z.Imie=imie??K.Wyb(G.Im);
		if(ka!=null){ z.Stale=true; z.Wizyta=ka.Wizyty+1; z.Cechy=new(ka.Cechy); z.Znane=new(ka.Znane); } else { int ile=K.Los.NextDouble()<.55?1:K.Los.NextDouble()<.5?2:0; while(z.Cechy.Count<ile){ var c=K.Wyb(CechyW); if(z.Cechy.Contains(c)||(G.BezK&&(c=="woda"||c=="lubiwode"))||(c=="maszynka"&&G.Tr.Length==0)||(c=="woda"&&z.Cechy.Contains("lubiwode"))||(c=="lubiwode"&&z.Cechy.Contains("woda"))) { if(K.Los.Next(8)==0) break; continue; } z.Cechy.Add(c); } }
		if(usl==null){ var m=new List<string>(); if(G.Kol) m.Add("szczotka"); if(!G.BezK) m.Add("kapiel"); if(G.Tr.Length>0) m.Add("strzyzenie"); m.Add("uszy"); m.Add("pazury"); m.Add("perfumy"); int ile=1+(K.Los.NextDouble()<.75?1:0)+(K.Los.NextDouble()<.4?1:0); var u=new List<string>(); if(G.Tr.Length>0&&K.Los.NextDouble()<.6) u.Add("strzyzenie"); while(u.Count<ile&&u.Count<m.Count){ var x=K.Wyb(m); if(!u.Contains(x)) u.Add(x); } usl=u.ToArray(); }
		z.Usl=Kolejnosc.Where(usl.Contains).ToList(); z.Mm=!z.Ma("strzyzenie")?0:G.Tr.Length>0?K.Wyb(G.Tr):G.Typ=="maly"?6:10;
		// klient czasem prosi o cos, co zwierzakowi zaszkodzi
		if(z.Usl.Count>0&&K.Los.NextDouble()<.3&&s.Dzien>1){ if(G.Podszerstek&&G.Typ=="pies"){ z.Blad="golenie"; z.Usl.Remove("szczotka"); if(!z.Ma("strzyzenie")) z.Usl.Add("strzyzenie"); z.Mm=6; } else if(G.BezK){ z.Blad="kapiel"; z.Usl.Remove("szczotka"); if(!z.Ma("kapiel")) z.Usl.Add("kapiel"); } else if(z.Ma("kapiel")&&G.Kol&&!z.Ma("szczotka")) z.Blad="koltuny"; z.Usl=Kolejnosc.Where(z.Ma).ToList(); }
		z.CenaBaz=Mathf.RoundToInt(Baza(z.Usl,gat)); z.Cena=Mathf.RoundToInt(z.CenaBaz*(typ=="ulica"?K.Losuj(1.3f,1.6f):K.Losuj(.95f,1.05f))); z.Nerw=K.Ogr(K.Losuj(.65f,1.25f)*G.N*(z.Cecha("spioch")?.6f:1)*(z.Cecha("wiercik")?1.25f:1),.45f,1.9f); z.Hojny=K.Losuj(.4f,1.4f)*(s.Ma("obrazy")?1.25f:1); z.Humor=K.Losuj(-.2f,.25f)+(s.Ma("rosliny")?.1f:0); z.Cierp=K.Losuj(300,440)*(s.Ma("fotele")?1.5f:1); z.Poczeka=K.Los.NextDouble()<.25; z.Gw=s.Gw; return z; }
	/// Porady do wyboru w rozmowie. Klucz porady trafnej == z.Blad (albo "pazury"/"wiecej" gdy dodatkowa usluga ma sens)
	public static List<string> Porady(Zlecenie z){ var l=new List<string>(); if(z.Ma("strzyzenie")&&z.Mm<=10) l.Add("golenie"); else if(z.Ma("strzyzenie")) l.Add("krocej"); if(z.Ma("kapiel")) l.Add(z.G.BezK||z.Blad==null?"kapiel":"koltuny"); if(!z.Ma("pazury")) l.Add("pazury"); if(!z.Ma("uszy")&&l.Count<3) l.Add("uszy"); return l.Take(3).ToList(); }
	/// Zlecenie bez uslug, do ktorych brakuje kosmetykow; cena spada w tej samej proporcji
	public static void Bez(Zlecenie z,List<string> bez){ float mn=z.Cena/Math.Max(1f,z.CenaBaz); z.Usl=z.Usl.Where(u=>!bez.Contains(u)).ToList(); z.CenaBaz=z.Usl.Count==0?0:Mathf.RoundToInt(Baza(z.Usl,z.Gat)); z.Cena=Mathf.RoundToInt(z.CenaBaz*mn); }
	/// Zwraca true, gdy rada byla trafna i klient ja przyjal
	public static bool Doradz(Zlecenie z,string p){ z.Doradzone=true; void Prz(params string[] u){ float mn=z.Cena/Math.Max(1f,z.CenaBaz); z.Usl=Kolejnosc.Where(u.Contains).ToList(); z.CenaBaz=Mathf.RoundToInt(Baza(z.Usl,z.Gat)); z.Cena=Mathf.RoundToInt(z.CenaBaz*mn); }
		if(p==z.Blad){ if(p=="golenie"){ Prz(z.Usl.Where(u=>u!="strzyzenie").Append("szczotka").ToArray()); z.Mm=0; } else if(p=="kapiel") Prz(z.Usl.Where(u=>u!="kapiel").Append("szczotka").ToArray()); else Prz(z.Usl.Append("szczotka").ToArray()); z.Blad=null; z.Humor+=.55f; return true; }
		if((p=="pazury"||p=="uszy")&&K.Los.NextDouble()<.62){ Prz(z.Usl.Append(p).ToArray()); z.Humor+=.12f; return true; }
		if(p!="pazury"&&p!="uszy"){ z.ZlaRada=true; z.Humor-=.25f; } return false; }
	public sealed class Wynik{ public Dictionary<string,float> Usl=new(); public float Mm,Rowno,SpMin=80,SpKon=80,Czysto=100,Czekal,Marka; public bool Odz,BezRecz; public int Ciecia; public bool Mokry; }
	/// Ocena wynika z faktycznego stanu siersci, spokoju, czasu i czystosci
	public static float Ocen(Zlecenie k,Wynik w){ float s=4.85f; int br=k.Usl.Count(u=>w.Usl.GetValueOrDefault(u)<.85f); s-=br*1.35f; foreach(var u in k.Usl){ float q=w.Usl.GetValueOrDefault(u); if(q>=.85f) s-=(1-q)*1.2f; } s-=K.Ogr(w.Mm,0,1)*2.2f+K.Ogr(w.Rowno,0,1)*.7f+w.Ciecia*.8f; if(w.SpMin<35) s-=.6f; if(w.SpMin<15) s-=.5f; if(w.SpKon>=80) s+=.3f; if(w.Czekal>170) s-=K.Ogr((w.Czekal-170)/110,0,1.2f); if(w.Czysto<65) s-=(65-w.Czysto)/65*.8f; if(w.Mokry) s-=1; s+=w.Marka*.15f+(w.Odz?.2f:0)-(w.BezRecz?.2f:0); if(k.Blad=="golenie"&&k.Ma("strzyzenie")) s-=1.1f; if(k.Blad=="koltuny") s-=.5f; s+=k.Humor; if(br>0) s=Math.Min(s,br==k.Usl.Count?1.9f:3.4f); return K.Ogr(s,1,5); }
	public static int Napiwek(Zlecenie k,float o)=>o<3.6f?0:Mathf.RoundToInt(k.Cena*K.Ogr((o-3.4f)*.14f*k.Hojny,0,.35f));
	static string Rodz(string pl,bool m){ if(!m) return pl; foreach(var (a,b) in new[]{("Jestem zachwycona","Jestem zachwycony"),("zachwycona","zachwycony"),("liczyłam","liczyłem"),("prosiłam","prosiłem"),("Znalazłam","Znalazłem"),("Miałam","Miałem"),("Czekałam","Czekałem"),("wyszłam","wyszedłem"),("zdążyłam","zdążyłem"),("Przechodziłam","Przechodziłem"),("chciałam","chciałem"),("poszłabym","poszedłbym")}) pl=pl.Replace(a,b); return pl; }
	static string Skr(string im){ int i=im.IndexOf(' '); return i<0?im:im[..(i+2)]+"."; }
	public static Opinia Opinia(Zlecenie k,Wynik w,float o,int dz){ int g=Math.Clamp(Mathf.RoundToInt(o),1,5); var T=new List<(string,string)>(); var im=k.Imie; void D(string e,string p)=>T.Add((e,p)); (string,string) W(params (string,string)[] l)=>K.Wyb(l);
		var br=k.Usl.Where(u=>w.Usl.GetValueOrDefault(u)<.85f).ToList();
		{ var t=Slowa.Los("opinia"+(g==2?1:g),k.Kto,im); T.Add((t.e,t.p)); }
		if(br.Count>0) D($"They skipped something: {U.NazUslJ(br[0],true).ToLower()}.",$"Coś pominięto: {U.NazUslJ(br[0],false).ToLower()}.");
		if(k.Doradzone&&!k.ZlaRada&&k.Humor>.3f) D("They gave me honest advice instead of just taking my money.","Dostałam uczciwą radę zamiast usługi, która by zaszkodziła."); if(k.Blad=="golenie"&&k.Ma("strzyzenie")) D("Nobody told me you should not shave this breed.","Nikt mi nie powiedział, że tej rasy się nie goli.");
		if(w.Mm>.3f) D("The cut is not the length I asked for.","Długość strzyżenia inna, niż prosiłam."); else if(w.Rowno>.45f) D("The cut is uneven in places.","Miejscami sierść jest nierówna."); if(w.Mokry) D("The coat was still damp when we left.","Sierść była jeszcze wilgotna przy odbiorze."); if(w.Ciecia>0) D("I found a small nick on the skin!","Znalazłam małe skaleczenie!"); if(w.SpMin<30) D("My pet came back shaking.","Zwierzak wrócił roztrzęsiony."); else if(w.SpKon>85&&g>=4) { if(K.Los.Next(3)==0) T.Add(W(("So calm and happy afterwards.","Po wizycie spokój i radość."),("Not a single whimper all visit.","Ani jednego pisku przez całą wizytę."),("We did not want to leave.","Nie chcieliśmy stamtąd wychodzić."),("Slept all the way home.","Całą drogę do domu smacznie przespaliśmy."))); }; if(w.Czekal>170) D("The wait was way too long.","Czekanie trwało zdecydowanie za długo."); if(w.Czysto<60){ var c=Slowa.Los("czysto_zle",k.Kto,im); if(T.Count>2) T.Insert(2,(c.e,c.p)); else T.Add((c.e,c.p)); } else if(w.Czysto>90&&g>=4&&T.Count<2&&Groomer.K.Los.Next(2)==0){ var c=Slowa.Los("czysto_dobrze",k.Kto,im); T.Add((c.e,c.p)); }
		return new(){O=(float)Math.Round(o,1),Kto=Skr(k.Im),Kid=k.Kto,Gat=k.Gat,En=string.Join(" ",T.Take(g>=4?2:3).Select(x=>x.Item1)),Pl=Rodz(string.Join(" ",T.Take(g>=4?2:3).Select(x=>x.Item2)),k.M).Replace("Dostałam",k.M?"Dostałem":"Dostałam"),D=dz}; }
	public static Opinia Zla(Zlecenie k,string en,string pl,int dz,float o)=>new(){O=o,Kto=Skr(k.Im),Kid=k.Kto,Gat=k.Gat,En=en,Pl=Rodz(pl,k.M),D=dz};
	public static string Dlug(int mm,bool e)=>mm<=8?(e?"very short":"bardzo krótko"):mm<=10?(e?"short":"na krótko"):mm<=13?(e?"fairly short":"dość krótko"):mm<=16?(e?"medium":"średnio"):(e?"nice and fluffy":"puszyście");
	/// Co mowi klient przy ladzie
	public static string Kwestia(Zlecenie k){ bool e=U.En; string P(string u)=>u switch{ "szczotka"=>e?"brush out those awful mats":"rozczesać te okropne kołtuny","kapiel"=>e?"give a proper bath and blow-dry":"porządnie wykąpać i wysuszyć","strzyzenie"=>k.Blad=="golenie"?(e?$"shave it all off, {k.Mm} mm, it is so hot outside":$"ogolić na {k.Mm} mm, bo taki upał"):(e?$"trim the coat {Dlug(k.Mm,true)}, {k.Mm} mm please":$"ostrzyc {Dlug(k.Mm,false)}, na {k.Mm} mm"),"uszy"=>e?"clean the ears":"wyczyścić uszy","pazury"=>e?"clip the nails":"obciąć pazury",_=>e?"finish with something that smells nice":"na koniec spryskać czymś ładnie pachnącym" };
		var l=k.Usl.Select(P).ToList(); string li=l.Count>1?string.Join(", ",l.Take(l.Count-1))+(e?" and ":" i ")+l[^1]:l[0],im=k.Imie,ra=k.G.Naz.ToLower();
		int nr=Math.Abs(k.Ton*7+k.Mm+k.Godz+k.Wizyta*5+im.Length); var pw=Slowa.Nr(k.Stale?"powrot":"powitanie",k.Kto,nr,im); var s=e?pw.e:pw.p; bool byl=s.Contains(im); if(k.Typ=="rezerwacja"&&!k.Stale) s+=e?$" We have a booking{(byl?"":$", {im}, {ra}")}.":$" Mamy rezerwację{(byl?"":$", {im}, {ra}")}."; else if(!byl) s+=e?$" This is {im}.":$" To {im}."; s+=" "+(e?"Please ":"Poproszę: ")+li+"."; if(k.Nerw>1.25f) s+=e?" Careful, loud noises are scary for this one.":" Proszę uważać, głośne dźwięki to u nas panika."; else if(k.Nerw<.7f) s+=e?" Very easy-going, you will see.":" Charakter anielski, zaraz to widać."; if(k.Poczeka) s+=e?" I will wait here, if that is all right.":" Jeśli można, poczekam na miejscu."; return s; }
	public static string Zegar(float m){ int h=(int)(m/60),q=(int)(m%60); return $"{h:00}:{q:00}"; }
	public static string Usd(float x){ var a=Math.Abs(x).ToString("#,0.00",U.Kult); return (x<-.004f?"−":"")+(U.En?"$"+a:a+" $"); }
	public static string Cena(int x)=>U.En?"$"+x:x+" $";
}
