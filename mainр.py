import telebot
from telebot import types
import random

# Вставьте сюда ТОКЕН от BotFather
TOKEN = "8569844115:AAHOZwyPhpyAdj4Gc8dxJCIBQjgI3DTsjZs"
bot = telebot.TeleBot(TOKEN)

# Словарь для временного хранения данных пользователей
user_data = {}


# ========================================
# КОМАНДА /start — главное меню
# ========================================
@bot.message_handler(commands=['start'])
def start_command(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    btn1 = types.KeyboardButton("💸 Быстрая операция")
    btn2 = types.KeyboardButton("📊 Анализ и отчёты")
    btn3 = types.KeyboardButton("🤖 Мой ИИ-помощник")
    btn4 = types.KeyboardButton("👨‍👩‍👧‍👦 Семья и общее")
    btn5 = types.KeyboardButton("⚙️ Настройки и данные")

    markup.add(btn1, btn2, btn3, btn4, btn5)

    welcome_text = """
    Добро пожаловать! 
💰 *Семейный Кошелёк* — ваш умный финансовый помощник!

🤖 *Что я умею:*
• Автоматически категоризировать все траты
• Давать персональные советы по экономии
• Моделировать сценарии "Что, если..."
• Помогать создать финансовую подушку
• Вести общий бюджет семьи

👇 *Используйте кнопки меню ниже:*
    """

    bot.send_message(message.chat.id, welcome_text,
                     reply_markup=markup, parse_mode='Markdown')

    # Сбрасываем состояние пользователя
    if message.chat.id in user_data:
        user_data[message.chat.id] = {}


# ========================================
# КОМАНДА /help
# ========================================
@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = """
📖 *Доступные команды:*

/start — Главное меню
/help — Эта справка
/balance — Текущий баланс
/stats — Краткая статистика
/add — Быстро добавить операцию
/goals — Мои финансовые цели
/tips — Советы от ИИ

*Основные функции:*
• 💸 Быстрая операция — добавить доход или расход
• 📊 Анализ и отчёты — графики и статистика
• 🤖 ИИ-помощник — умные советы и прогнозы
• 👨‍👩‍👧‍👦 Семья — общий бюджет с семьёй
• ⚙️ Настройки — персонализация
    """
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')


# ========================================
# КОМАНДА /stats — быстрая статистика
# ========================================
@bot.message_handler(commands=['stats'])
def stats_command(message):
    stats_text = """
📊 *Ваша статистика за текущий месяц:*

💰 *Доходы:* 85 500 ₽
💸 *Расходы:* 62 300 ₽
📈 *Баланс:* 23 200 ₽

🏆 *Топ категорий расходов:*
1. 🍔 Еда: 18 500 ₽ (30%)
2. 🚗 Транспорт: 12 000 ₽ (19%)
3. 🏠 Квартира: 10 000 ₽ (16%)
4. 🎉 Развлечения: 8 500 ₽ (14%)
5. 📱 Связь: 3 500 ₽ (6%)

💡 *Совет от ИИ:* Попробуйте сократить траты на развлечения на 15% на следующей неделе.
    """
    bot.send_message(message.chat.id, stats_text, parse_mode='Markdown')


# ========================================
# КОМАНДА /balance — текущий баланс
# ========================================
@bot.message_handler(commands=['balance'])
def balance_command(message):
    balance_text = """
💰 *Ваши текущие балансы:*

💳 *Основная карта:* 45 200 ₽
💳 *Кредитная карта:* -15 000 ₽
💵 *Наличные:* 5 000 ₽
🏦 *Сберегательный счёт:* 150 000 ₽

📊 *Итого:* 185 200 ₽

🛡️ *Финансовая подушка:* 65 000 ₽ (65% от цели)
🎯 *Цель "Отпуск":* 25 000 ₽ (50% от цели)
    """
    bot.send_message(message.chat.id, balance_text, parse_mode='Markdown')


# ========================================
# КОМАНДА /add — быстрый ввод операции
# ========================================
@bot.message_handler(commands=['add'])
def add_command(message):
    # Устанавливаем состояние "ожидание суммы"
    if message.chat.id not in user_data:
        user_data[message.chat.id] = {}
    user_data[message.chat.id]['state'] = 'waiting_amount'

    bot.send_message(message.chat.id,
                     "💸 *Добавление операции*\n\nВведите сумму:",
                     parse_mode='Markdown')


# ========================================
# ОБРАБОТКА КНОПОК ГЛАВНОГО МЕНЮ
# ========================================
@bot.message_handler(func=lambda message: True)
def handle_menu_buttons(message):
    if message.text == "💸 Быстрая операция":
        start_quick_operation(message)
    elif message.text == "📊 Анализ и отчёты":
        show_analytics_menu(message)
    elif message.text == "🤖 Мой ИИ-помощник":
        show_ai_assistant(message)
    elif message.text == "👨‍👩‍👧‍👦 Семья и общее":
        show_family_menu(message)
    elif message.text == "⚙️ Настройки и данные":
        show_settings_menu(message)
    else:
        # Проверяем, не вводит ли пользователь сумму для операции
        if message.chat.id in user_data and user_data[message.chat.id].get('state') == 'waiting_amount':
            handle_operation_amount(message)
        else:
            bot.send_message(message.chat.id,
                             "👆 Используйте кнопки меню или команды. /help — справка",
                             parse_mode='Markdown')


# ========================================
# ФУНКЦИЯ: БЫСТРАЯ ОПЕРАЦИЯ
# ========================================
def start_quick_operation(message):
    """Начало сценария быстрой операции"""
    user_data[message.chat.id] = {'state': 'waiting_amount'}

    bot.send_message(message.chat.id,
                     "💸 *Быстрая операция*\n\n"
                     "Введите сумму (например: 1500 или 99.90):",
                     parse_mode='Markdown')


def handle_operation_amount(message):
    """Обработка введенной суммы"""
    try:
        amount = float(message.text.replace(',', '.'))
        user_data[message.chat.id]['amount'] = amount
        user_data[message.chat.id]['state'] = 'waiting_category'

        # Имитация предсказания категории ИИ
        predicted_category = predict_category(amount)

        # Создаем клавиатуру с категориями
        markup = types.InlineKeyboardMarkup(row_width=2)

        # Основные категории
        markup.add(
            types.InlineKeyboardButton("🍔 Еда", callback_data="cat_food"),
            types.InlineKeyboardButton("🚗 Транспорт", callback_data="cat_transport")
        )
        markup.add(
            types.InlineKeyboardButton("🏠 Квартира", callback_data="cat_home"),
            types.InlineKeyboardButton("👕 Одежда", callback_data="cat_clothes")
        )
        markup.add(
            types.InlineKeyboardButton("🎉 Развлечения", callback_data="cat_entertainment"),
            types.InlineKeyboardButton("🏥 Здоровье", callback_data="cat_health")
        )
        markup.add(
            types.InlineKeyboardButton("📱 Связь", callback_data="cat_communication"),
            types.InlineKeyboardButton("💵 Зарплата", callback_data="cat_income")
        )

        # Специальные кнопки
        markup.add(
            types.InlineKeyboardButton("📷 Чек по фото", callback_data="photo_receipt"),
            types.InlineKeyboardButton("📍 По геолокации", callback_data="by_location")
        )
        markup.add(
            types.InlineKeyboardButton("➕ Новая категория", callback_data="new_category"),
            types.InlineKeyboardButton("🚫 Отмена", callback_data="cancel_operation")
        )

        if predicted_category:
            text = (f"💰 *Сумма:* {amount} ₽\n\n"
                    f"🤖 *ИИ предполагает:* {predicted_category}\n"
                    f"Выберите категорию:")
        else:
            text = f"💰 *Сумма:* {amount} ₽\n\nВыберите категорию:"

        bot.send_message(message.chat.id, text,
                         reply_markup=markup, parse_mode='Markdown')

    except ValueError:
        bot.send_message(message.chat.id,
                         "❌ Пожалуйста, введите число.\nПример: *1500* или *99.90*",
                         parse_mode='Markdown')


def predict_category(amount):
    """Имитация предсказания категории ИИ"""
    predictions = [
        ("🍔 Еда", "Вероятность 85%"),
        ("🚗 Транспорт", "Вероятность 70%"),
        ("🏠 Квартира", "Вероятность 40%"),
        ("🎉 Развлечения", "Вероятность 30%")
    ]

    if amount < 500:
        return "🍔 Еда (кофе/перекус)"
    elif 500 <= amount < 2000:
        return "🚗 Транспорт (такси/бензин)"
    elif 2000 <= amount < 10000:
        return "🛒 Супермаркет"
    else:
        return "🏠 Квартира (коммуналка/аренда)"


# ========================================
# ФУНКЦИЯ: АНАЛИТИКА И ОТЧЁТЫ
# ========================================
def show_analytics_menu(message):
    """Показ меню аналитики"""
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("📅 Отчёт за месяц", callback_data="report_month"),
        types.InlineKeyboardButton("📉 Динамика", callback_data="report_trend")
    )
    markup.add(
        types.InlineKeyboardButton("🎯 Мои бюджеты", callback_data="budgets"),
        types.InlineKeyboardButton("🛡️ Подушка", callback_data="safety_fund")
    )
    markup.add(
        types.InlineKeyboardButton("📊 Топ категорий", callback_data="top_categories"),
        types.InlineKeyboardButton("📈 Сравнить с прошлым месяцем", callback_data="compare_month")
    )
    markup.add(
        types.InlineKeyboardButton("📤 Экспорт данных", callback_data="export_data"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="back_main")
    )

    bot.send_message(message.chat.id,
                     "📊 *Анализ и отчёты*\n\n"
                     "Выберите тип отчёта:",
                     reply_markup=markup, parse_mode='Markdown')


# ========================================
# ФУНКЦИЯ: ИИ-ПОМОЩНИК
# ========================================
def show_ai_assistant(message):
    """Показ меню ИИ-помощника"""
    # Проверяем, есть ли срочные уведомления
    notifications = check_ai_notifications()

    message_text = "🤖 *Ваш финансовый ассистент*\n\n"

    if notifications:
        message_text += f"⚠️ *Срочное уведомление:*\n{notifications}\n\n"

    message_text += "Что вас интересует?"

    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("🔮 Что, если...", callback_data="ai_whatif"),
        types.InlineKeyboardButton("💡 Персональный совет", callback_data="ai_advice")
    )
    markup.add(
        types.InlineKeyboardButton("🔄 Оптимизировать бюджеты", callback_data="ai_optimize"),
        types.InlineKeyboardButton("💰 Прогноз платежей", callback_data="ai_forecast")
    )
    markup.add(
        types.InlineKeyboardButton("⚠️ Проверить аномалии", callback_data="ai_anomalies"),
        types.InlineKeyboardButton("📅 План на месяц", callback_data="ai_month_plan")
    )
    markup.add(
        types.InlineKeyboardButton("🎯 Поставить цель", callback_data="ai_goal"),
        types.InlineKeyboardButton("⚙️ Настройки ИИ", callback_data="ai_settings")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.send_message(message.chat.id, message_text,
                     reply_markup=markup, parse_mode='Markdown')


def check_ai_notifications():
    """Проверка уведомлений от ИИ"""
    notifications = [
        "⚠️ Траты на развлечения на 40% выше среднего",
        "💰 Через 5 дней платеж по кредиту 15 000 ₽",
        "🎯 Вы близки к достижению цели 'Ноутбук' (85%)"
    ]
    return random.choice(notifications) if random.random() > 0.5 else None


# ========================================
# ФУНКЦИЯ: СЕМЬЯ И ОБЩЕЕ
# ========================================
def show_family_menu(message):
    """Показ меню семьи"""
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("👁️ Общий баланс семьи", callback_data="family_balance"),
        types.InlineKeyboardButton("📊 Кто сколько потратил", callback_data="family_spent")
    )
    markup.add(
        types.InlineKeyboardButton("🎪 Наши общие цели", callback_data="family_goals"),
        types.InlineKeyboardButton("➡️ Запросить деньги", callback_data="family_request")
    )
    markup.add(
        types.InlineKeyboardButton("💸 Перевод в семье", callback_data="family_transfer"),
        types.InlineKeyboardButton("➕ Пригласить в семью", callback_data="family_invite")
    )
    markup.add(
        types.InlineKeyboardButton("⚙️ Управление семьёй", callback_data="family_manage"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="back_main")
    )

    bot.send_message(message.chat.id,
                     "👨‍👩‍👧‍👦 *Семья и общее*\n\n"
                     "Управление семейным бюджетом:",
                     reply_markup=markup, parse_mode='Markdown')


# ========================================
# ФУНКЦИЯ: НАСТРОЙКИ И ДАННЫЕ
# ========================================
def show_settings_menu(message):
    """Показ меню настроек"""
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("✏️ Управление категориями", callback_data="settings_categories"),
        types.InlineKeyboardButton("💳 Счета и карты", callback_data="settings_accounts")
    )
    markup.add(
        types.InlineKeyboardButton("🔔 Уведомления", callback_data="settings_notifications"),
        types.InlineKeyboardButton("🔄 Синхронизация с банком", callback_data="settings_sync")
    )
    markup.add(
        types.InlineKeyboardButton("👤 Профиль", callback_data="settings_profile"),
        types.InlineKeyboardButton("🎨 Тема оформления", callback_data="settings_theme")
    )
    markup.add(
        types.InlineKeyboardButton("📖 Справка и обучение", callback_data="settings_help"),
        types.InlineKeyboardButton("🗑️ Удалить мои данные", callback_data="settings_delete")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.send_message(message.chat.id,
                     "⚙️ *Настройки и данные*\n\n"
                     "Выберите раздел для настройки:",
                     reply_markup=markup, parse_mode='Markdown')


# ========================================
# ОБРАБОТЧИК НАЖАТИЙ НА ОНЛАЙН-КНОПКИ
# ========================================
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    # Навигация назад
    if call.data == "back_main":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        btn1 = types.KeyboardButton("💸 Быстрая операция")
        btn2 = types.KeyboardButton("📊 Анализ и отчёты")
        btn3 = types.KeyboardButton("🤖 Мой ИИ-помощник")
        btn4 = types.KeyboardButton("👨‍👩‍👧‍👦 Семья и общее")
        btn5 = types.KeyboardButton("⚙️ Настройки и данные")
        markup.add(btn1, btn2, btn3, btn4, btn5)

        bot.edit_message_text("🏠 *Главное меню*\n\nВыберите действие:",
                              call.message.chat.id, call.message.message_id,
                              reply_markup=None, parse_mode='Markdown')
        bot.send_message(call.message.chat.id, "👇 Используйте меню ниже:",
                         reply_markup=markup, parse_mode='Markdown')

    # Отмена операции
    elif call.data == "cancel_operation":
        if call.message.chat.id in user_data:
            user_data[call.message.chat.id] = {}
        bot.edit_message_text("❌ Операция отменена",
                              call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown')

    # Выбор категории для операции
    elif call.data.startswith("cat_"):
        category_map = {
            "cat_food": "🍔 Еда",
            "cat_transport": "🚗 Транспорт",
            "cat_home": "🏠 Квартира",
            "cat_clothes": "👕 Одежда",
            "cat_entertainment": "🎉 Развлечения",
            "cat_health": "🏥 Здоровье",
            "cat_communication": "📱 Связь",
            "cat_income": "💵 Зарплата"
        }

        category = category_map.get(call.data, "Другое")
        amount = user_data.get(call.message.chat.id, {}).get('amount', 0)

        # Сохраняем операцию (в реальном приложении - в БД)
        if call.message.chat.id in user_data:
            user_data[call.message.chat.id]['category'] = category
            user_data[call.message.chat.id]['state'] = 'completed'

        # Показываем подтверждение с дополнительными действиями
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("💬 Добавить комментарий", callback_data="add_comment"),
            types.InlineKeyboardButton("📷 Прикрепить чек", callback_data="add_receipt")
        )
        markup.add(
            types.InlineKeyboardButton("🔄 Сделать регулярной", callback_data="make_recurring"),
            types.InlineKeyboardButton("✅ Готово", callback_data="operation_done")
        )

        bot.edit_message_text(
            f"✅ *Операция сохранена!*\n\n"
            f"💰 *Сумма:* {amount} ₽\n"
            f"📂 *Категория:* {category}\n\n"
            f"💡 *Совет ИИ:* {generate_advice(category, amount)}\n\n"
            f"Дополнительные действия:",
            call.message.chat.id, call.message.message_id,
            reply_markup=markup, parse_mode='Markdown'
        )

    # Аналитика и отчёты
    elif call.data == "report_month":
        month_report = """
📅 *Отчёт за текущий месяц:*

💰 *Общий баланс:* 185 200 ₽
📈 *Доходы:* 85 500 ₽ (+12% к прошлому месяцу)
📉 *Расходы:* 62 300 ₽ (+8% к прошлому месяцу)

🏆 *Топ-3 категорий расходов:*
1. 🍔 Еда: 18 500 ₽ (30%)
2. 🚗 Транспорт: 12 000 ₽ (19%)
3. 🏠 Квартира: 10 000 ₽ (16%)

🎯 *Бюджеты:*
• Еда: 18 500/20 000 ₽ (93%)
• Развлечения: 8 500/6 000 ₽ (142%) ⚠️
• Транспорт: 12 000/15 000 ₽ (80%)

🤖 *Рекомендация ИИ:*
"Сократите траты на развлечения на 2500 ₽ на следующей неделе, чтобы уложиться в бюджет."
        """
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("📊 Показать график", callback_data="show_chart"))
        markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="analytics_menu"))

        bot.edit_message_text(month_report, call.message.chat.id,
                              call.message.message_id, reply_markup=markup, parse_mode='Markdown')

    # ИИ-помощник: сценарий "Что, если..."
    elif call.data == "ai_whatif":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("🏠 Купить машину", callback_data="whatif_car"),
            types.InlineKeyboardButton("💰 Взять кредит", callback_data="whatif_loan")
        )
        markup.add(
            types.InlineKeyboardButton("📈 Увеличить доход", callback_data="whatif_income"),
            types.InlineKeyboardButton("💸 Сократить расходы", callback_data="whatif_expense")
        )
        markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="ai_menu"))

        bot.edit_message_text(
            "🔮 *Сценарий 'Что, если...'*\n\n"
            "Смоделируйте финансовые решения:\n\n"
            "• 🏠 *Купить машину* — кредит или накопления?\n"
            "• 💰 *Взять кредит* — как изменится бюджет?\n"
            "• 📈 *Увеличить доход* — найти подработку\n"
            "• 💸 *Сократить расходы* — оптимизация бюджета\n\n"
            "Выберите сценарий:",
            call.message.chat.id, call.message.message_id,
            reply_markup=markup, parse_mode='Markdown'
        )

    # ИИ-помощник: персональный совет
    elif call.data == "ai_advice":
        advice = generate_personal_advice()
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("✅ Внедрить", callback_data="implement_advice"),
            types.InlineKeyboardButton("✏️ Изменить", callback_data="modify_advice")
        )
        markup.add(
            types.InlineKeyboardButton("🤔 Объясни расчёт", callback_data="explain_advice"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="ai_menu")
        )

        bot.edit_message_text(advice, call.message.chat.id,
                              call.message.message_id, reply_markup=markup,
                              parse_mode='Markdown')

    # Семья: общий баланс
    elif call.data == "family_balance":
        family_text = """
👨‍👩‍👧‍👦 *Семья 'Смирновы'*

💰 *Общий баланс:* 325 000 ₽
👥 *Участников:* 3

*Балансы участников:*
👨 Папа (Алексей): 185 200 ₽
👩 Мама (Мария): 98 500 ₽
👧 Дочь (София): 41 300 ₽
👦 Сын (Влад) 24 200 ₽

*Общие цели:*
🏝️ Отпуск: 65 000/120 000 ₽ (54%)
🛋️ Ремонт: 25 000/200 000 ₽ (13%)
🚗 Новая машина: 15 000/800 000 ₽ (2%)

💡 *Совет ИИ:* Предлагаю всем отложить по 5000 ₽ в копилку 'Отпуск' в этом месяце.
        """
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("💸 Распределить средства", callback_data="family_distribute"))
        markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="family_menu"))

        bot.edit_message_text(family_text, call.message.chat.id,
                              call.message.message_id, reply_markup=markup,
                              parse_mode='Markdown')

    # Настройки: категории
    elif call.data == "settings_categories":
        categories_text = """
✏️ *Управление категориями*

*Ваши категории:*
✅ 🍔 Еда (используется 156 раз)
✅ 🚗 Транспорт (используется 89 раз)
✅ 🏠 Квартира (используется 12 раз)
✅ 👕 Одежда (используется 45 раз)
✅ 🎉 Развлечения (используется 67 раз)

*Действия:*
1. Нажмите на категорию для редактирования
2. Добавьте новую категорию
3. Настройте правила автоматической категоризации
        """
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("➕ Новая категория", callback_data="add_category"),
            types.InlineKeyboardButton("⚙️ Правила", callback_data="category_rules")
        )
        markup.add(
            types.InlineKeyboardButton("📊 Статистика", callback_data="category_stats"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="settings_menu")
        )

        bot.edit_message_text(categories_text, call.message.chat.id,
                              call.message.message_id, reply_markup=markup,
                              parse_mode='Markdown')

    # Показ подменю (возврат к предыдущему меню)
    elif call.data == "analytics_menu":
        show_analytics_menu_edit(call)
    elif call.data == "ai_menu":
        show_ai_assistant_edit(call)
    elif call.data == "family_menu":
        show_family_menu_edit(call)
    elif call.data == "settings_menu":
        show_settings_menu_edit(call)

    # Другие callback-обработчики
    elif call.data == "operation_done":
        if call.message.chat.id in user_data:
            user_data[call.message.chat.id] = {}
        bot.edit_message_text("✅ Операция успешно сохранена!",
                              call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown')

    bot.answer_callback_query(call.id)


# ========================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ========================================

def generate_advice(category, amount):
    """Генерация совета ИИ для операции"""
    advice_map = {
        "🍔 Еда": f"Вы тратите на еду {amount} ₽. Попробуйте готовить дома 1 раз в неделю больше.",
        "🚗 Транспорт": f"Транспортные расходы {amount} ₽. Рассмотрите каршеринг для экономии.",
        "🎉 Развлечения": f"Развлечения на {amount} ₽. Предлагаю сократить на 20% в следующем месяце.",
        "💵 Зарплата": f"Отлично! Рекомендую отложить 10% ({amount * 0.1:.0f} ₽) в подушку безопасности."
    }
    return advice_map.get(category, "Сохраняйте баланс между тратами и накоплениями.")


def generate_personal_advice():
    """Генерация персонального совета от ИИ"""
    advice_list = [
        "💰 *Совет ИИ:* Я вижу, что в этом месяце вы потратили на развлечения на 20% больше. Предлагаю компенсировать это, сократив бюджет на обеды в ресторанах на следующей неделе. Можно перевести 1500 ₽ в копилку 'Ремонт'?",
        "📊 *Совет ИИ:* У вас стабильный доход. Рекомендую автоматизировать откладывание 15% зарплаты в финансовую подушку. Сейчас это около 12 000 ₽ в месяц.",
        "🎯 *Совет ИИ:* Вы близки к достижению цели 'Отпуск' (85%). Ускорьте накопления, сократив ненужные подписки на 1500 ₽ в месяц.",
        "⚠️ *Совет ИИ:* Обнаружена аномалия: траты на транспорт выросли на 40%. Это связано с повышением цен на бензин. Рассмотрите альтернативные маршруты.",
        "🔄 *Совет ИИ:* Ваши бюджеты распределены неоптимально. Предлагаю автоматически перераспределить 5000 ₽ из 'Развлечения' в 'Инвестиции'."
    ]
    return random.choice(advice_list)


# Функции для редактирования сообщений с меню
def show_analytics_menu_edit(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("📅 Отчёт за месяц", callback_data="report_month"),
        types.InlineKeyboardButton("📉 Динамика", callback_data="report_trend")
    )
    markup.add(
        types.InlineKeyboardButton("🎯 Мои бюджеты", callback_data="budgets"),
        types.InlineKeyboardButton("🛡️ Подушка", callback_data="safety_fund")
    )
    markup.add(
        types.InlineKeyboardButton("📊 Топ категорий", callback_data="top_categories"),
        types.InlineKeyboardButton("📈 Сравнить с прошлым месяцем", callback_data="compare_month")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.edit_message_text("📊 *Анализ и отчёты*\n\nВыберите тип отчёта:",
                          call.message.chat.id, call.message.message_id,
                          reply_markup=markup, parse_mode='Markdown')


def show_ai_assistant_edit(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🔮 Что, если...", callback_data="ai_whatif"),
        types.InlineKeyboardButton("💡 Персональный совет", callback_data="ai_advice")
    )
    markup.add(
        types.InlineKeyboardButton("🔄 Оптимизировать бюджеты", callback_data="ai_optimize"),
        types.InlineKeyboardButton("💰 Прогноз платежей", callback_data="ai_forecast")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.edit_message_text("🤖 *ИИ-помощник*\n\nВыберите функцию:",
                          call.message.chat.id, call.message.message_id,
                          reply_markup=markup, parse_mode='Markdown')


def show_family_menu_edit(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("👁️ Общий баланс семьи", callback_data="family_balance"),
        types.InlineKeyboardButton("📊 Кто сколько потратил", callback_data="family_spent")
    )
    markup.add(
        types.InlineKeyboardButton("🎪 Наши общие цели", callback_data="family_goals"),
        types.InlineKeyboardButton("➡️ Запросить деньги", callback_data="family_request")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.edit_message_text("👨‍👩‍👧‍👦 *Семья и общее*\n\nУправление семейным бюджетом:",
                          call.message.chat.id, call.message.message_id,
                          reply_markup=markup, parse_mode='Markdown')


def show_settings_menu_edit(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("✏️ Управление категориями", callback_data="settings_categories"),
        types.InlineKeyboardButton("💳 Счета и карты", callback_data="settings_accounts")
    )
    markup.add(
        types.InlineKeyboardButton("🔔 Уведомления", callback_data="settings_notifications"),
        types.InlineKeyboardButton("🔄 Синхронизация с банком", callback_data="settings_sync")
    )
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_main"))

    bot.edit_message_text("⚙️ *Настройки и данные*\n\nВыберите раздел для настройки:",
                          call.message.chat.id, call.message.message_id,
                          reply_markup=markup, parse_mode='Markdown')


# ========================================
# ЗАПУСК БОТА
# ========================================
if __name__ == '__main__':
    print("🤖 Бот 'Семейный кошелёк' запущен!")
    print("📱 Откройте Telegram и найдите вашего бота")
    print("🚀 Нажмите /start для начала работы")
    bot.infinity_polling()