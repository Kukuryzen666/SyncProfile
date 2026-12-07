# ⭐ SyncProfile — Синхронизация профилей для AyuGram и exteraGram

[![Version](https://img.shields.io/badge/version-10.3.32-blue.svg?style=for-the-badge)](https://github.com/Kukuryzen666/SyncProfile/releases/latest)
[![Clients](https://img.shields.io/badge/Clients-AyuGram%20%7C%20exteraGram-8A2BE2.svg?style=for-the-badge)](https://github.com/Kukuryzen666/SyncProfile)
[![Server](https://img.shields.io/badge/Server-sync.six--seven.win-0088cc.svg?style=for-the-badge)](https://sync.six-seven.win)

**SyncProfile** — плагин для Telegram-клиентов (**AyuGram** и **exteraGram**), разработанный на базе [exteraGram Plugin SDK](https://plugins.exteragram.app/docs) и [ZwyLib](https://github.com/Zwyx/ZwyLib).

Плагин позволяет синхронизировать и отображать локальные параметры профиля (Telegram Premium, цвет имени и ответов, цвет обложки, анимированные эмодзи-статусы, фоновые узоры и видеоаватары) между пользователями в реальном времени, а также разблокирует отправку кастомных премиум-эмодзи.

> 💡 Сервер синхронизации по умолчанию — `https://sync.six-seven.win`.
> 
> 🛠️ *Желаете поднять свой приватный бэкенд? Ознакомьтесь с [SyncProfile-Selfhosted](https://github.com/Kukuryzen666/SyncProfile-Selfhosted).*

---

## 🌟 Ключевые возможности

### 🎨 Кастомизация и цвета профиля
- **Официальная палитра цветов Telegram**: выбор цветов имени/реплаев (0–20) и обложки профиля (0–15).
- **Фоновые узоры (Icon Patterns)**: привязка любого Document ID эмодзи для заливки фона имени и карточки.
- **Анимированные эмодзи-статусы**: установка любого анимированного эмодзи рядом с именем.
- **Анимированные видеоаватары**: мгновенное и плавное воспроизведение видеоаватаров в диалогах и карточках пользователей.

### 🔓 Local Premium и кастомные эмодзи (exteraGram & AyuGram)
- **Отправка премиум-эмодзи из клавиатуры без официальной подписки**: отправляйте любые кастомные эмодзи в сообщения — они не вырезаются сервером Telegram.
- **Двусторонняя видимость**: кастомные эмодзи, отправленные из exteraGram, отображаются и анимируются в AyuGram, и наоборот.

### 🔄 Умная синхронизация (Delta-Sync)
- **Дельта-синхронизация**: плагин запрашивает только новые и изменённые данные, экономя заряд батареи и сетевой трафик.
- **Автозагрузка при очистке**: мгновенное автоматическое восстановление базы профилей при сбросе локального кэша.
- **Постоянная подпись SyncProfile**: отметка `⚡ Этот пользователь использует SyncProfile` в профилях участников базы.

### 👥 Поддержка мульти-аккаунтов
- Независимая настройка и сохранение параметров до 4 аккаунтов.
- Публикация отдельного аккаунта или **всех аккаунтов сразу** нажатием одной кнопки.

---

## 🚀 Установка (в 3 шага)

### Шаг 1: Скачайте файлы плагина
| Версия | Клиент | Назначение |
| :--- | :--- | :--- |
| 📥 [**`sync_ayugram.plugin`**](https://github.com/Kukuryzen666/SyncProfile/releases/latest/download/sync_ayugram.plugin) | **AyuGram** | Полная интеграция с нативным `localPremium` и палитрой цветов AyuGram. |
| 📥 [**`sync_exteragram.plugin`**](https://github.com/Kukuryzen666/SyncProfile/releases/latest/download/sync_exteragram.plugin) | **exteraGram** | Синхронизация профилей и отправка кастомных эмодзи. |
| 📥 [**`zwylib.plugin`**](https://github.com/Kukuryzen666/SyncProfile/releases/latest/download/zwylib.plugin) | *Оба клиента* | Вспомогательная библиотека UI/утилит (если не была установлена ранее). |

### Шаг 2: Установите в Telegram
1. Перешлите скачанные файлы `.plugin` в свой чат **«Избранное»** (*Saved Messages*).
2. Нажмите на файл `zwylib.plugin` -> выберите **«Установить плагин»** (*Install*).
3. Нажмите на файл `sync_ayugram.plugin` (или `sync_exteragram.plugin`) -> выберите **«Установить плагин»**.

### Шаг 3: Настройте профиль
1. Перейдите в *Настройки -> Плагины -> SyncProfile*.
2. Откройте **«Изменить профиль в боте»** и нажмите **«Старт»** в личном чате.
3. Выберите поле и отправьте значение от нужного Telegram-аккаунта. Локальные настройки отображения доступны в плагине.

---

## 📋 Сравнение редакций

| Функция | `sync_ayugram.plugin` | `sync_exteragram.plugin` |
| :--- | :---: | :---: |
| **Синхронизация цветов имени и обложки** | ✅ | ✅ |
| **Эмодзи-статусы и фоновые паттерны** | ✅ | ✅ |
| **Анимированные видеоаватары** | ✅ | ✅ |
| **Встроенная отправка кастомных эмодзи** | ✅ *(через AyuGram)* | ✅ *(встроенный метод)* |
| **Мульти-аккаунты (до 4 слотов)** | ✅ | ✅ |
| **Быстрая Delta-Sync с sync.six-seven.win** | ✅ | ✅ |

---

## 📦 Релизы и документация

- Все версии и файлы плагинов доступны на странице [**GitHub Releases**](https://github.com/Kukuryzen666/SyncProfile/releases/latest).
- Полная история обновлений представлена в [**CHANGELOG.md**](https://github.com/Kukuryzen666/SyncProfile/blob/main/CHANGELOG.md).

---

## 🤝 Авторы и благодарности

- **Автор проекта:** [@Kukuryzen](https://github.com/Kukuryzen666)
- **Разработка, оптимизация и аудит:** Проект разработан и оптимизирован при участии **Antigravity AI (Google DeepMind)** в режиме парного программирования.

