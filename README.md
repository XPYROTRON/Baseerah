# Baseerah | بصيرة

**Baseerah** is a modern Islamic multiple-choice quiz game designed for learning, revision, and competition. The project is inspired by the energetic style of TV quiz shows, while keeping an Islamic educational identity with Arabic and English support.

**بصيرة** هو برنامج مسابقات إسلامية بنظام اختيار من متعدد، مصمم للتعلم والمراجعة والمنافسة بطريقة عصرية وجذابة. يدعم البرنامج اللغة العربية والإنجليزية، ويهدف إلى تقديم تجربة تعليمية ممتعة ومنظمة.

---

## ✨ Main Idea

Baseerah presents Islamic and related educational questions in a clean quiz-game interface. The player can choose the number of questions, difficulty level, and categories, then answer MCQ questions with immediate feedback and explanations.

The goal is to make Islamic knowledge more accessible, interactive, and enjoyable for students, families, mosques, teachers, and anyone interested in structured religious learning.

---

## 🌍 Languages

- Arabic interface and questions
- English interface and questions
- Right-to-left Arabic support
- Left-to-right English support

---

## 📚 Question Bank

The project is designed around a large offline question bank with **20,000+ MCQ questions**.

Each question can include:

- Arabic question text
- English question text
- Four answer choices
- Correct answer
- Difficulty level
- Category
- Explanation
- Source or reference field

> ⚠️ Note: The large question database is intended as an educational starting point. Before public, academic, or official religious use, the content should be reviewed by qualified scholars or subject experts.

---

## 🧠 Categories

Baseerah includes the following categories:

1. Aqeedah — العقيدة
2. Hadith & Hadith Sciences — الحديث وعلومه
3. Quran & Quranic Sciences — القرآن وعلومه
4. Family Fiqh — فقه الأسرة
5. Fiqh & Usul — الفقه وأصوله
6. Manners & Ethics — الآداب والأخلاق
7. Knowledge & Dawah — العلم والدعوة
8. Comparative Religion — علوم مقارنة الأديان
9. Psychological Sciences — العلوم النفسية
10. Social Sciences — العلوم الاجتماعية
11. History & Seerah — التاريخ والسيرة
12. Education — التربية
13. Islamic Governance — السياسة الشرعية

---

## 🎯 Difficulty Levels

The quiz system supports different difficulty levels, allowing the player to customize the test experience:

- Easy
- Medium
- Hard
- Expert / Very Hard
- Mixed difficulty

This makes the game suitable for beginners, students, advanced learners, and competitive quiz sessions.

---

## 🎮 Gameplay Features

- Multiple-choice questions
- Selectable quiz length
- Selectable difficulty
- Selectable categories
- Score tracking
- Answer validation
- Explanation after answering
- Offline play
- Modern dark Islamic-inspired theme
- Arabic and English mode

---

## 🖥️ Platform

The current version targets Linux desktop systems, especially Ubuntu and Debian-based distributions.

Supported package format:

- `.deb` for Ubuntu/Debian
- `.zip` source archive

Future possible targets:

- AppImage
- Flatpak
- Snap
- Android APK
- Web version

---

## 📦 Installation

Download the latest `.deb` package from the Releases page, then install it with:

```bash
sudo apt install ./baseerah.deb
```

Run the application:

```bash
baseerah
```

If an older version is installed, remove it first:

```bash
sudo apt remove baseerah
sudo apt install ./baseerah.deb
```

---

## 🛠️ Development

Baseerah is currently built as a lightweight Linux desktop application.

Core goals of the codebase:

- Keep the app offline-first
- Keep the UI simple and fast
- Support Arabic text correctly
- Make question data easy to expand
- Allow future packaging for multiple platforms

Suggested project structure:

```text
baseerah/
├── app/
├── assets/
│   ├── icons/
│   └── styles/
├── data/
│   └── questions.json
├── packaging/
│   └── debian/
└── README.md
```

---

## 🧩 Planned Improvements

Planned or suggested features:

- Better question review system
- Scholar-reviewed question sets
- Import/export questions as JSON or CSV
- User profiles
- Achievement badges
- Timer mode
- Tournament mode
- Classroom or mosque competition mode
- Sound effects
- Android version
- Online leaderboard as an optional feature

---

## 🎨 Design Direction

The visual identity is inspired by:

- Dark navy backgrounds
- Gold highlights
- Islamic geometric patterns
- Rounded modern cards
- Quiz-show style answer buttons
- Clear readable typography

The goal is to make the app feel modern, respectful, and exciting without losing its educational purpose.

---

## ⚠️ Religious Content Disclaimer

This application is an educational software project. Any religious content, especially generated or imported question banks, should be carefully verified before being used for teaching, publication, exams, or official religious programs.

The maintainers welcome corrections, improvements, and scholarly review.

---

## 🤝 Contributing

Contributions are welcome, especially in the following areas:

- Correcting questions
- Adding references
- Improving Arabic and English wording
- Enhancing the UI
- Packaging for more platforms
- Adding tests
- Reviewing religious accuracy

Suggested contribution workflow:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

---

## 📜 License

This project is intended as an open-source educational project. Add your preferred license file, such as MIT, GPL, or another suitable license.

---

## الاسم العربي

**بصيرة**

## English Name

**Baseerah**

**Test your knowledge. Elevate your insight.**
