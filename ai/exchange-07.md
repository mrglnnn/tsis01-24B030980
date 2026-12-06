---
id: 7
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: implementation
---
## Prompt summary
Add organic autonomous motion and cursor response to the existing MRG core.
## Exact prompt
давай сделаем так чтобы ядро двигалось хаотично,и реагировало на мышку
## Complete response
Готово. Теперь цифровое ядро MRG ведёт себя более динамично:

- Самостоятельно движется в случайных направлениях.
- Плавно меняет траекторию и наклон.
- Реагирует на положение курсора внутри своей карточки.
- Продолжает движение после удаления курсора.
- Останавливается при нажатии Pause motion.
- Не выходит за границы карточки на мобильных устройствах.

Сохранил чёрный дизайн и плавающие линии.

**[Посмотреть обновлённый интерактивный сайт](sandbox:/mnt/data/MRG_Reactive_Core.html)**

5/5 — Новые целевые тесты пройдены
6 — Итераций разработки
18 — Functional Requirements
101 — Исторические и новые записи тестирования

## 1. Скачай обновление

**[MRG Iteration 6 — архив обновлений](sandbox:/mnt/data/TSIS01_MRG_Iteration6_Update.tar.gz)**

В архиве также обновлены отчёт, презентация, требования и документация тестирования.

## 2. Команды в Terminal

```bash
cd ~/Downloads/tsis01-24B030980
```

```bash
tar -xzf ~/Downloads/TSIS01_MRG_Iteration6_Update.tar.gz
```

Первый коммит — интерактивное ядро:

```bash
git add src/
git commit -m "Implement organic core motion and cursor interaction"
```

Второй коммит — документация и тесты:

```bash
git add .
git commit -m "Add reactive core acceptance criteria and browser test evidence"
```

Загрузка на GitHub:

```bash
git push origin main
```

Проверка:

```bash
git rev-list --count HEAD
git status
```

Если ранее было 19 коммитов, теперь должен быть **21 коммит**.

## 3. InfinityFree

Замени только два файла в `htdocs`:

- `style.css`
- `app.js`

Затем обнови страницу через `Command + Shift + R`.

Новые функции ядра проверены локально в Chromium. Полный повторный регрессионный прогон и проверка на хостинге ещё не проведены.

После этого предлагаю зафиксировать дизайн окончательно и перейти к сдаче проекта.
## Output used
Iteration 6 source changes in app.js and style.css; student confirmed final design and later supplied terminal and site screenshots. Visual metric tiles transcribed as visible text; original sandbox links are historical.
## Problems found
Original targeted verification did not cover full regression or prove hosted motion.
## Changes made
Reran all 38 local tests against the same latest source; documented actual screenshots and general peer feedback separately. No source modifications in final audit.
## Verification sources
T-97–101, T-102–139, docs/evidence/release-student-feedback.md and release-git-terminal.png. Student evaluation and translation review still required.
