import html, pathlib
d = pathlib.Path(__file__).parent
tpl = (d / "page.tpl.html").read_text()
ck = '<li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#f07a1a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
utm = (d / "utmify.txt").read_text()

F = [
 (1, "Banheiro", "Torneira pingando", "🚰", "15 min · fácil", "Reparo R$ 10 a 25", ["Feche o registro", "Tire a manopla", "Troque o reparo", "Monte e teste"], 100),
 (2, "Banheiro", "Descarga que não para de correr", "🚽", "20 min · fácil", "Kit reparo R$ 25 a 50", ["Feche o registro do vaso", "Abra a caixa", "Troque a borracha do fundo", "Regule a boia"], 120),
 (3, "Banheiro", "Chuveiro com água fraca", "🚿", "10 min · fácil", "Vinagre R$ 5", ["Desligue o disjuntor", "Tire o espalhador", "Deixe 1h no vinagre", "Esfregue e recoloque"], 80),
 (4, "Banheiro", "Ralo do box entupido", "🛁", "25 min · fácil", "Bicarbonato R$ 8", ["Tire a grelha", "Puxe o cabelo", "Bicarbonato + vinagre", "Água quente"], 100),
 (9, "Banheiro", "Vaso sanitário entupido", "🪠", "20 min · fácil", "Desentupidor R$ 15", ["Não dê descarga", "Detergente + água morna", "Espere 15 min", "Use o desentupidor"], 150),
 (30, "Cozinha", "Torneira da cozinha pingando", "🍳", "15 min · fácil", "Reparo R$ 10 a 25", ["Feche o registro", "Tire a manopla", "Troque o reparo", "Teste"], 100),
 (34, "Cozinha", "Gaveta saindo do trilho", "🗄️", "15 min · fácil", "Parafusos R$ 5", ["Tire a gaveta", "Veja a corrediça", "Reaperte os parafusos", "Encaixe de volta"], 80),
 (55, "Portas e janelas", "Porta rangendo", "🚪", "5 min · fácil", "Lubrificante R$ 15", ["Ache a dobradiça", "Aplique o lubrificante", "Abra e feche", "Limpe o excesso"], 60),
 (56, "Portas e janelas", "Fechadura emperrada", "🔑", "10 min · fácil", "Grafite R$ 10", ["Aplique grafite no miolo", "Gire a chave várias vezes", "Repita se precisar", "Teste a lingueta"], 120),
 (80, "Paredes e piso", "Buraco de prego na parede", "🧱", "20 min · fácil", "Massa R$ 15", ["Limpe o furo", "Aplique a massa", "Espere secar e lixe", "Retoque a tinta"], 90),
 (105, "Elétrica básica", "Trocar tomada que não funciona", "🔌", "20 min · médio", "Tomada R$ 12", ["Desligue o disjuntor", "Solte a tomada velha", "Ligue os fios na nova", "Parafuse e teste"], 90),
 (127, "Móveis e casa", "Pendurar TV na parede", "📺", "40 min · médio", "Suporte R$ 40", ["Ache o lugar sem cano", "Marque e fure", "Bucha e parafuso", "Encaixe a TV"], 150),
]

def ficha(n, com, ti, ic, tempo, custo, passos, eco):
    ol = "".join(f"<li>{html.escape(p)}</li>" for p in passos)
    return (f'<div class="fc"><div class="topo"><span class="num">FICHA {n:03d}</span><span class="com">{html.escape(com)}</span></div>'
            f'<div class="ti">{html.escape(ti)}</div><div class="ilu">{ic}</div>'
            f'<div class="inf"><div>Tempo<b>{html.escape(tempo)}</b></div><div>Comprar<b>{html.escape(custo)}</b></div></div>'
            f'<ol>{ol}</ol><div class="eco">💰 Economia: R$ {eco}</div></div>')

import glob, os
fs=[str(d/"fichas"/f"ficha-{int(n):03d}.webp") for n in (d/"fichas"/"ordem.txt").read_text().split()]
slides="".join(f'<div class="slide"><img src="fichas/{os.path.basename(f)}" alt="Ficha {os.path.basename(f)[6:9]}" width="680" height="962" loading="{'eager' if i<4 else 'lazy'}" decoding="async"></div>' for i,f in enumerate(fs))
mock = ficha(*F[1]) + ficha(*F[7]) + ficha(*F[0])
out = (tpl.replace("{{CK}}", ck).replace("{{UTMIFY}}", utm)
          .replace("{{SLIDES}}", slides).replace("{{MOCK}}", mock))
(d / "index.html").write_text(out)
print(len(out))
