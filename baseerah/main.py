#!/usr/bin/env python3
# Baseerah | بصيرة - GTK/Pango RTL game UI

import json, os, random
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, Pango, GLib

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(APP_DIR, 'data', 'questions.json')
VERSION = '1.1.3'

CATEGORIES = [
    ('العقيدة','Aqeedah','📖'), ('الحديث وعلومه','Hadith Sciences','☰'), ('القران وعلومه','Quranic Sciences','☪'),
    ('فقه الاسرة','Family Fiqh','👪'), ('الفقه وأصوله','Fiqh and Usul','⚖'), ('الآداب والأخلاق','Manners and Ethics','♥'),
    ('العلم والدعوة','Knowledge and Dawah','📣'), ('علوم مقارنة الاديان','Comparative Religion','🌍'), ('العلوم النفسية','Psychological Sciences','✦'),
    ('العلوم الإجتماعية','Social Sciences','👥'), ('التاريخ والسيرة','History and Seerah','🏛'), ('التربية','Education','🎓'),
    ('السياسة الشرعية','Islamic Governance','🏦')
]
CATEGORY_AR = [c[0] for c in CATEGORIES]

CSS = b'''
window { background: #07111f; color: #ffffff; }
.root { background: #07111f; }
.sidebar { background: linear-gradient(180deg, #0d2338, #081827); border: 1px solid rgba(218,171,77,0.35); border-radius: 18px; padding: 16px; }
.mainpanel { background: linear-gradient(135deg, #0a1727, #0f263d); border-left: 1px solid #d7a84b; padding: 18px; }
.card { background: rgba(255,255,255,0.075); border: 1px solid rgba(255,255,255,0.18); border-radius: 18px; padding: 14px; }
.cardgold { background: rgba(13,31,50,0.92); border: 1px solid rgba(215,168,75,0.80); border-radius: 18px; padding: 18px; }
.logo-title { color: #d7a84b; font-size: 42px; font-weight: 900; }
.logo-sub { color: #f4c866; font-size: 22px; letter-spacing: 4px; }
.navbtn { background: rgba(255,255,255,0.075); color: #ffffff; border-radius: 13px; padding: 10px; font-size: 15px; font-weight: 800; border: 1px solid rgba(255,255,255,0.14); }
.navbtn:hover { background: rgba(215,168,75,0.20); }
.navactive { background: rgba(20,120,70,0.50); color: #f8d57a; }
.metric-title { color: #e6bb57; font-size: 14px; font-weight: 900; }
.metric-value { color: #ffffff; font-size: 21px; font-weight: 900; }
.metric-red { color: #ff4d43; font-size: 22px; font-weight: 900; }
question { color: #ffffff; }
.question-text { color: #ffffff; font-size: 26px; font-weight: 900; }
.answerbtn { background: rgba(255,255,255,0.065); color: #ffffff; border-radius: 14px; padding: 11px; font-size: 20px; font-weight: 900; border: 1px solid rgba(255,255,255,0.18); }
.answerbtn:hover { background: rgba(215,168,75,0.18); }
.correct { background: rgba(35,150,70,0.55); border: 1px solid rgba(87,220,116,0.80); }
.wrong { background: rgba(150,35,40,0.55); border: 1px solid rgba(255,86,76,0.80); }
.badge { background: rgba(255,255,255,0.18); color: #ffffff; border-radius: 99px; padding: 6px; font-size: 18px; font-weight: 900; }
.badgegold { background: rgba(215,168,75,0.22); color: #f4c866; border: 1px solid #d7a84b; border-radius: 18px; padding: 10px; font-size: 18px; font-weight: 900; }
.explain-title { color: #e6bb57; font-size: 18px; font-weight: 900; }
.explain { color: #e7eef7; font-size: 16px; }
.primary { background: #d7a84b; color: #07111f; border-radius: 14px; padding: 12px; font-size: 17px; font-weight: 900; }
secondary { color: #ffffff; }
.secondary { background: rgba(255,255,255,0.075); color: #ffffff; border-radius: 14px; padding: 12px; font-size: 17px; font-weight: 900; }
setup-label { color: #ffffff; }
.setup-label { color: #f8d57a; font-weight: 900; font-size: 16px; }
.footer { color: rgba(255,255,255,0.40); font-size: 13px; }
'''


def load_questions():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    out=[]
    for i,q in enumerate(data):
        cat = q.get('category_ar') or q.get('category') or CATEGORY_AR[i % len(CATEGORY_AR)]
        out.append({
            'id': q.get('id', f'BQ{i+1:05d}'),
            'category_ar': cat,
            'category_en': q.get('category_en') or next((en for ar,en,_ in CATEGORIES if ar==cat), cat),
            'difficulty_ar': q.get('difficulty_ar') or q.get('difficulty') or 'صعب',
            'difficulty_en': q.get('difficulty_en') or 'Hard',
            'question_ar': q.get('question_ar') or q.get('question') or 'سؤال',
            'question_en': q.get('question_en') or q.get('question') or 'Question',
            'answers_ar': q.get('answers_ar') or q.get('answers') or [],
            'answers_en': q.get('answers_en') or q.get('answers') or [],
            'correct_index': int(q.get('correct_index', q.get('correct', q.get('correctIndex', 0)))),
            'explanation_ar': q.get('explanation_ar') or q.get('explanation') or '',
            'explanation_en': q.get('explanation_en') or q.get('explanation') or '',
            'source': q.get('source','')
        })
    return out

class BaseerahApp(Gtk.Window):
    def __init__(self):
        super().__init__(title='Baseerah | بصيرة')
        self.set_default_size(1360, 820)
        self.set_size_request(1360, 820)
        self.set_resizable(False)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.connect('destroy', Gtk.main_quit)
        icon_path = os.path.join(APP_DIR, 'assets', 'baseerah.svg')
        if os.path.exists(icon_path):
            try:
                self.set_icon_from_file(icon_path)
            except Exception:
                pass
        provider=Gtk.CssProvider(); provider.load_from_data(CSS)
        Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        self.language='ar'; self.questions_all=load_questions(); self.quiz=[]; self.index=0; self.score=0; self.selected=False
        self.current_category=None; self.current_difficulty='mixed'; self.count=10
        self.seconds=30; self.timer_id=None
        self.build_shell(); self.show_home()

    @property
    def rtl(self): return self.language=='ar'
    def t(self, ar, en): return ar if self.rtl else en
    def cat_name(self, q): return q['category_ar'] if self.rtl else q['category_en']
    def diff_name(self, q): return q['difficulty_ar'] if self.rtl else q['difficulty_en']

    def lbl(self, text, css=None, size=None, bold=False, wrap=True):
        l=Gtk.Label(label=text)
        l.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        # Fill the available width, then align the rendered text inside the label.
        # Using END alone makes the label shrink to its text and can look left-aligned
        # inside wider cards/buttons.
        l.set_hexpand(True)
        l.set_halign(Gtk.Align.FILL)
        l.set_xalign(1.0 if self.rtl else 0.0)
        l.set_justify(Gtk.Justification.RIGHT if self.rtl else Gtk.Justification.LEFT)
        l.set_line_wrap(wrap); l.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        l.get_pango_context().set_base_dir(Pango.Direction.RTL if self.rtl else Pango.Direction.LTR)
        if css: l.get_style_context().add_class(css)
        if size or bold:
            attrs=Pango.AttrList()
            if size: attrs.insert(Pango.attr_size_new(size*1024))
            if bold: attrs.insert(Pango.attr_weight_new(Pango.Weight.BOLD))
            l.set_attributes(attrs)
        return l

    def make_card(self, child, gold=False):
        b=Gtk.Box(orientation=Gtk.Orientation.VERTICAL); b.get_style_context().add_class('cardgold' if gold else 'card'); b.pack_start(child, True, True, 0); return b

    def btn(self, text, cb, css='secondary'):
        b=Gtk.Button(label=text); b.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR); b.get_style_context().add_class(css); b.connect('clicked', cb); return b

    def build_shell(self):
        self.root=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0); self.root.get_style_context().add_class('root'); self.add(self.root)
        self.sidebar=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10); self.sidebar.set_size_request(260,-1); self.sidebar.get_style_context().add_class('sidebar')
        self.main=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14); self.main.get_style_context().add_class('mainpanel')
        # sidebar remains on the left like the screenshot, content is RTL/right-aligned.
        self.root.pack_start(self.sidebar, False, False, 0); self.root.pack_start(self.main, True, True, 0)

    def clear_box(self, box):
        for c in box.get_children(): box.remove(c)

    def rebuild_sidebar(self):
        self.clear_box(self.sidebar)
        emblem=self.lbl('☪\n📖', None, 58, True, False); emblem.set_justify(Gtk.Justification.CENTER); emblem.set_xalign(.5); emblem.set_halign(Gtk.Align.CENTER)
        self.sidebar.pack_start(emblem, False, False, 0)
        title=self.lbl('بصيرة', 'logo-title', None, True, False); title.set_xalign(.5); title.set_halign(Gtk.Align.CENTER); self.sidebar.pack_start(title, False, False, 0)
        sub=self.lbl('Baseerah', 'logo-sub', None, True, False); sub.set_xalign(.5); sub.set_halign(Gtk.Align.CENTER); self.sidebar.pack_start(sub, False, False, 10)
        nav=[('⌂  '+self.t('الصفحة الرئيسية','Home'), self.show_home),('▦  '+self.t('الفئات','Categories'), self.show_categories),('▶  '+self.t('اختبار جديد','New Quiz'), self.show_home),('▥  '+self.t('النتائج','Results'), self.show_result),('⚙  '+self.t('الإعدادات','Settings'), self.show_home),('ⓘ  '+self.t('حول البرنامج','About'), self.show_about)]
        for txt,cb in nav:
            b=self.btn(txt, lambda w, f=cb: f(), 'navbtn'); self.sidebar.pack_start(b, False, False, 0)
        self.sidebar.pack_end(self.lbl(f'{self.t("الإصدار","Version")} {VERSION}', 'footer'), False, False, 5)
        lang=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4); lang.set_direction(Gtk.TextDirection.RTL)
        ar=self.btn('العربية', lambda *_: self.set_lang('ar'), 'primary' if self.rtl else 'secondary')
        en=self.btn('English', lambda *_: self.set_lang('en'), 'primary' if not self.rtl else 'secondary')
        lang.pack_start(ar, True, True, 0); lang.pack_start(en, True, True, 0); self.sidebar.pack_end(lang, False, False, 8)

    def set_lang(self, lang):
        self.language=lang; self.show_home()

    def show_home(self, *_):
        if self.timer_id: GLib.source_remove(self.timer_id); self.timer_id=None
        self.rebuild_sidebar(); self.clear_box(self.main)
        self.main.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        self.main.pack_start(self.metrics_row(), False, False, 0)
        hero=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        hero.pack_start(self.lbl(self.t('بصيرة | Baseerah', 'Baseerah | بصيرة'), 'question-text'), False, False, 0)
        hero.pack_start(self.lbl(self.t('لعبة مسابقات إسلامية MCQ بواجهة عصرية، عربية/إنجليزية، مع 20,000 سؤال غير مكرر وصعب وموزع على الفئات المحددة.', 'Modern bilingual Islamic MCQ quiz with 20,000 unique hard/expert questions across the selected categories.'), 'explain'), False, False, 0)
        self.main.pack_start(self.make_card(hero, True), False, False, 0)
        setup=Gtk.Grid(column_spacing=12, row_spacing=12); setup.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        self.category_combo=Gtk.ComboBoxText(); self.category_combo.append_text(self.t('كل الفئات','All categories'))
        for ar,en,_ in CATEGORIES: self.category_combo.append_text(ar if self.rtl else en)
        self.category_combo.set_active(0)
        self.diff_combo=Gtk.ComboBoxText();
        for ar,en in [('مختلط','Mixed'),('صعب','Hard'),('صعب جداً','Expert')]: self.diff_combo.append_text(ar if self.rtl else en)
        self.diff_combo.set_active(0)
        self.count_combo=Gtk.ComboBoxText();
        for n in ['10','20','50','100','200']: self.count_combo.append_text(n)
        self.count_combo.set_active(0)
        rows=[(self.t('الفئة','Category'), self.category_combo),(self.t('المستوى','Difficulty'), self.diff_combo),(self.t('عدد الأسئلة','Question count'), self.count_combo)]
        for r,(lab,widget) in enumerate(rows):
            setup.attach(self.lbl(lab,'setup-label'), 0, r, 1, 1); setup.attach(widget, 1, r, 1, 1)
        self.main.pack_start(self.make_card(setup), False, False, 0)
        self.main.pack_start(self.btn(self.t('ابدأ الاختبار','Start Quiz'), self.start_quiz, 'primary'), False, False, 0)
        self.show_all()

    def metrics_row(self):
        row=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12); row.set_homogeneous(True)
        metrics=[(self.t('الفئة','Category'), self.t('كل الفئات','All'), '📖'),(self.t('المستوى','Difficulty'), self.t('صعب','Hard'), '▮'),(self.t('السؤال','Question'), '0 / 0', '▦'),(self.t('النقاط','Score'), str(self.score), '☆'),(self.t('الوقت المتبقي','Time left'), f'00:{self.seconds:02d}', '◷')]
        for title,val,icon in metrics:
            col=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10); col.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
            txt=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4); txt.pack_start(self.lbl(title,'metric-title'),False,False,0); txt.pack_start(self.lbl(val,'metric-value'),False,False,0)
            col.pack_start(self.lbl(icon,'badge',24,True,False),False,False,0); col.pack_start(txt,True,True,0); row.pack_start(self.make_card(col),True,True,0)
        return row

    def start_quiz(self, *_):
        idx=self.category_combo.get_active(); pool=self.questions_all[:]
        if idx>0:
            ar=CATEGORIES[idx-1][0]; pool=[q for q in pool if q['category_ar']==ar]
        didx=self.diff_combo.get_active()
        if didx==1: pool=[q for q in pool if q['difficulty_ar']=='صعب']
        elif didx==2: pool=[q for q in pool if q['difficulty_ar']=='صعب جداً']
        self.count=int(self.count_combo.get_active_text() or '10')
        random.shuffle(pool); self.quiz=pool[:self.count] if pool else self.questions_all[:self.count]
        self.index=0; self.score=0; self.show_question()

    def show_question(self):
        if self.timer_id: GLib.source_remove(self.timer_id)
        self.seconds=30; self.timer_id=GLib.timeout_add_seconds(1, self.tick)
        self.selected=False; self.rebuild_sidebar(); self.clear_box(self.main)
        q=self.quiz[self.index]; answers=q['answers_ar'] if self.rtl else q['answers_en']; question=q['question_ar'] if self.rtl else q['question_en']

        # Keep the navigation buttons visible. The question/answers/explanation area
        # is scrollable, so when the explanation appears the lower buttons no longer
        # jump out of the window.
        content=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        content.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        scroller=Gtk.ScrolledWindow()
        scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroller.set_shadow_type(Gtk.ShadowType.NONE)
        scroller.add(content)
        self.main.pack_start(scroller, True, True, 0)

        content.pack_start(self.quiz_metrics(q), False, False, 0)
        qb=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14); qb.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        badge=self.lbl(self.t(f'سؤال\n{self.index+1}', f'Q\n{self.index+1}'), 'badgegold', None, True, False); badge.set_justify(Gtk.Justification.CENTER); badge.set_xalign(.5); badge.set_hexpand(False)
        qb.pack_start(badge, False, False, 0); qb.pack_start(self.lbl(question,'question-text'), True, True, 0)
        content.pack_start(self.make_card(qb, True), False, False, 0)
        self.answer_buttons=[]
        letters_ar=['أ','ب','ج','د']; letters_en=['A','B','C','D']
        for i,ans in enumerate(answers[:4]):
            b=Gtk.Button(); b.get_style_context().add_class('answerbtn'); b.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
            h=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14); h.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
            h.set_hexpand(True)
            badge=self.lbl(letters_ar[i] if self.rtl else letters_en[i], 'badge', None, True, False); badge.set_xalign(.5); badge.set_halign(Gtk.Align.CENTER); badge.set_hexpand(False)
            txt=self.lbl(ans, None, 18, True); txt.set_hexpand(True); txt.set_halign(Gtk.Align.FILL); txt.set_xalign(1.0 if self.rtl else 0.0)
            h.pack_start(badge, False, False, 0); h.pack_start(txt, True, True, 0)
            b.add(h); b.connect('clicked', self.choose_answer, i); self.answer_buttons.append(b); content.pack_start(b, False, False, 0)
        self.feedback=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.feedback.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        content.pack_start(self.feedback, False, False, 0)
        nav=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14); nav.set_homogeneous(True)
        nav.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        nav.pack_start(self.btn(self.t('السؤال السابق','Previous'), self.prev_question, 'secondary'), True, True, 0)
        nav.pack_start(self.btn(self.t('عرض الشرح','Show explanation'), self.show_explanation_only, 'secondary'), True, True, 0)
        nav.pack_start(self.btn(self.t('السؤال التالي','Next question'), self.next_question, 'primary'), True, True, 0)
        self.main.pack_end(nav, False, False, 0)
        self.show_all()

    def quiz_metrics(self,q):
        row=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12); row.set_homogeneous(True)
        metrics=[(self.t('الفئة','Category'), self.cat_name(q),'📖'),(self.t('المستوى','Difficulty'), self.diff_name(q),'▮'),(self.t('السؤال','Question'), f'{self.index+1} / {len(self.quiz)}','▦'),(self.t('النقاط','Score'), str(self.score),'☆'),(self.t('الوقت المتبقي','Time left'), f'00:{self.seconds:02d}','◷')]
        self.time_label=None
        for title,val,icon in metrics:
            col=Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10); col.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
            txt=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4); txt.pack_start(self.lbl(title,'metric-title'),False,False,0)
            v=self.lbl(val,'metric-red' if title==self.t('الوقت المتبقي','Time left') else 'metric-value')
            if title==self.t('الوقت المتبقي','Time left'): self.time_label=v
            txt.pack_start(v,False,False,0); col.pack_start(self.lbl(icon,'badge',24,True,False),False,False,0); col.pack_start(txt,True,True,0); row.pack_start(self.make_card(col),True,True,0)
        return row

    def tick(self):
        self.seconds-=1
        if self.time_label: self.time_label.set_text(f'00:{max(0,self.seconds):02d}')
        if self.seconds<=0 and not self.selected:
            self.choose_answer(None, -1)
            return False
        return True

    def choose_answer(self, _btn, idx):
        if self.selected: return
        self.selected=True
        if self.timer_id: GLib.source_remove(self.timer_id); self.timer_id=None
        q=self.quiz[self.index]; correct=q['correct_index']
        if idx==correct: self.score+=10
        for i,b in enumerate(self.answer_buttons):
            if i==correct: b.get_style_context().add_class('correct')
            elif i==idx: b.get_style_context().add_class('wrong')
            b.set_sensitive(False)
        self.show_explanation_only()

    def show_explanation_only(self,*_):
        if not hasattr(self,'feedback'): return
        self.clear_box(self.feedback)
        q=self.quiz[self.index]
        exp=q['explanation_ar'] if self.rtl else q['explanation_en']
        src=q.get('source','')
        box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        box.pack_start(self.lbl(self.t('الشرح  📚','Explanation  📚'),'explain-title'), False, False, 0)
        box.pack_start(self.lbl(exp + (self.t(f'\nالمصدر: {src}', f'\nSource: {src}') if src else ''),'explain'), False, False, 0)
        self.feedback.pack_start(self.make_card(box), False, False, 0); self.show_all()

    def next_question(self,*_):
        if self.index+1>=len(self.quiz): self.show_result()
        else: self.index+=1; self.show_question()
    def prev_question(self,*_):
        if self.index>0: self.index-=1; self.show_question()

    def show_result(self,*_):
        if self.timer_id: GLib.source_remove(self.timer_id); self.timer_id=None
        self.rebuild_sidebar(); self.clear_box(self.main)
        total=max(1,len(self.quiz)); pct=round((self.score/(total*10))*100)
        box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        box.pack_start(self.lbl(self.t('النتيجة النهائية','Final Result'),'question-text'),False,False,0)
        box.pack_start(self.lbl(self.t(f'{self.score} نقطة من {total*10} — {pct}%', f'{self.score} points of {total*10} — {pct}%'),'logo-title'),False,False,0)
        self.main.pack_start(self.make_card(box, True), False, False, 0)
        self.main.pack_start(self.btn(self.t('اختبار جديد','New Quiz'), self.show_home, 'primary'), False, False, 0)
        self.show_all()

    def show_categories(self,*_):
        # Keep the window size fixed: categories are placed inside a scroller
        # instead of allowing the grid to request a taller window.
        self.rebuild_sidebar(); self.clear_box(self.main)
        header=self.lbl(self.t('الفئات', 'Categories'), 'question-text')
        self.main.pack_start(header, False, False, 0)
        grid=Gtk.Grid(column_spacing=12,row_spacing=12)
        grid.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        grid.set_column_homogeneous(True)
        for i,(ar,en,ic) in enumerate(CATEGORIES):
            card=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=8)
            card.set_size_request(220, 118)
            card.pack_start(self.lbl(ic,None,28,True,False),False,False,0)
            card.pack_start(self.lbl(ar if self.rtl else en,'metric-value'),False,False,0)
            grid.attach(self.make_card(card), i%4, i//4, 1, 1)
        scroller=Gtk.ScrolledWindow()
        scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroller.set_shadow_type(Gtk.ShadowType.NONE)
        scroller.add(grid)
        self.main.pack_start(self.make_card(scroller, True), True, True, 0)
        self.show_all()

    def show_about(self,*_):
        # About content is also scrollable so it never changes the fixed window size.
        self.rebuild_sidebar(); self.clear_box(self.main)
        txt=self.t('بصيرة برنامج مسابقات إسلامية ثنائي اللغة. يحتوي هذا الإصدار على 20,000 سؤال غير مكرر وصعب/صعب جداً مولدة كبنك أولي يحتاج مراجعة علمية قبل النشر العام.', 'Baseerah is a bilingual Islamic quiz app. This build includes 20,000 hard/expert draft questions that require scholarly review before public release.')
        body=Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        body.set_direction(Gtk.TextDirection.RTL if self.rtl else Gtk.TextDirection.LTR)
        body.pack_start(self.lbl(self.t('حول البرنامج','About'), 'question-text'), False, False, 0)
        body.pack_start(self.lbl(txt,'explain'), False, False, 0)
        body.pack_start(self.lbl(self.t(f'الإصدار {VERSION}', f'Version {VERSION}'), 'footer'), False, False, 0)
        scroller=Gtk.ScrolledWindow()
        scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroller.set_shadow_type(Gtk.ShadowType.NONE)
        scroller.add(body)
        self.main.pack_start(self.make_card(scroller, True), True, True, 0)
        self.show_all()

def main():
    app=BaseerahApp(); app.show_all(); Gtk.main()
if __name__=='__main__': main()
