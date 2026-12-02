import html
import streamlit as st
from rag import ask

st.set_page_config(
	page_title="DOHOON | AI Architecture Norm Assistant",
	page_icon="🏛️",
	layout="centered",
)

st.markdown("""
<style>
.stApp { background: #F4F8FC; }
.hero {
	background: linear-gradient(135deg, #1F4E79, #2E75B6);
	padding: 28px 30px; border-radius: 16px; margin-bottom: 24px;
}
.hero h1 { color: #FFFFFF; margin: 0; font-size: 2rem; }
.hero p { color: #DCE9F5; margin: 6px 0 0 0; }
[data-testid="stVerticalBlockBorderWrapper"] {
	background: #FFFFFF; border-radius: 12px;
}
.card-title { font-weight: 700; color: #1F4E79; margin-bottom: 6px; }
.src {
	background: #EAF1F8; border-left: 5px solid #1F4E79;
	padding: 12px 14px; border-radius: 10px; margin: 8px 0; color: #0B2545;
}
.src small { color: #4A5A6A; }
div.stButton > button {
	background: #1F4E79; color: #FFFFFF; border: none;
	border-radius: 10px; padding: 10px 24px; font-weight: 600;
}
div.stButton > button:hover { background: #2E75B6; color: #FFFFFF; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero" style="display:flex;align-items:center;gap:18px;">
<svg width="64" height="64" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
<rect width="64" height="64" rx="14" fill="#FFFFFF"/>
<path d="M32 12 L54 24 H10 Z" fill="#1F4E79"/>
<rect x="15" y="28" width="6" height="18" rx="1" fill="#1F4E79"/>
<rect x="29" y="28" width="6" height="18" rx="1" fill="#1F4E79"/>
<rect x="43" y="28" width="6" height="18" rx="1" fill="#1F4E79"/>
<rect x="10" y="48" width="44" height="5" rx="2" fill="#2E75B6"/>
</svg>
<div>
<h1>AI Architecture Norm Assistant</h1>
<p>Қазақстанның құрылыс нормалары бойынша ЖИ-көмекші · DOHOON</p>
</div>
</div>
""", unsafe_allow_html=True)


def show_result(answer, hits):
	with st.container(border=True):
		st.markdown('<div class="card-title">💬 Жауап / Ответ</div>', unsafe_allow_html=True)
		st.markdown(answer)

	st.markdown('<div class="card-title">📄 Дереккөздер / Источники</div>', unsafe_allow_html=True)
	if hits:
		for h in hits:
			source = html.escape(str(h["source"]))
			page = html.escape(str(h["page"]))
			text = html.escape(h["text"][:300])
			st.markdown(
				f'<div class="src"><b>{source}</b>, бет {page}<br><small>{text}...</small></div>',
				unsafe_allow_html=True,
			)
	else:
		st.caption("Дереккөз табылмады / Источники не найдены")


tab1, tab2 = st.tabs(["🔎 Сұрақ қою / Вопрос", "⚖️ Салыстыру / Сравнение"])

with tab1:
	question = st.text_area("Сұрағыңызды жазыңыз / Введите вопрос", height=110)
	if st.button("Жауап алу / Получить ответ", key="ask_btn"):
		if question.strip():
			with st.spinner("Іздеп жатырмын..."):
				answer, hits = ask(question)
			show_result(answer, hits)
		else:
			st.warning("Алдымен сұрақ жазыңыз.")

with tab2:
	st.caption("Ескі және жаңа норманы салыстыру / Сравнение старой и новой нормы")
	old_norm = st.text_input("Ескі норма / Старая норма", placeholder="Мысалы: СНиП ...")
	new_norm = st.text_input("Жаңа норма / Новая норма", placeholder="Мысалы: СП РК ...")
	topic = st.text_input("Тақырып / Тема", placeholder="Мысалы: баспалдақ ені")
	if st.button("Салыстыру / Сравнить", key="cmp_btn"):
		if old_norm.strip() and new_norm.strip():
			q = (f"{old_norm} және {new_norm} нормаларын салыстыр. "
				 f"Тақырып: {topic}. Айырмашылығы қандай?")
			with st.spinner("Салыстырып жатырмын..."):
				answer, hits = ask(q)
			show_result(answer, hits)
		else:
			st.warning("Ескі және жаңа норманы жазыңыз.")

st.markdown("---")
st.caption("DOHOON · ҚазБСҚА · АжиОЗ 25-5")
