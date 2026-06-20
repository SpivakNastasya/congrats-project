import webbrowser
import os

# Создаём HTML-страницу, куда вставляем и твой текст, и картинки
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Летнее поздравление для Александра</title>
</head>
<body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; background-color: #fdfbf7; color: #444; padding: 40px; line-height: 1.6;">
    
    <h1 style="color: #e74c3c; margin-bottom: 30px;">🌞 Л Е Т Н Е Е  П О З Д Р А В Л Е Н И Е  ДЛЯ  АЛЕКСАНДРА! 🌞</h1>

    <p style="font-size: 1.1em; max-width: 700px; margin: 0 auto;">
        Александр, сегодня твой день — и пусть он станет началом самого яркого, счастливого и успешного года в твоей жизни!<br>
        Пусть солнце светит только для тебя, а ветер приносит только добрые вести.<br>
        Желаем, чтобы каждый твой шаг был уверенным, а каждое решение — верным.<br>
        Пусть удача идёт с тобой рука об руку, не отставая ни на шаг.<br>
        Пусть все твои мечты, даже самые смелые, начинают сбываться уже сегодня.
    </p>

    <p style="font-size: 1.1em; max-width: 700px; margin: 30px auto;">
        Желаем, чтобы работа приносила не только доход, но и искреннее удовольствие.<br>
        Пусть рядом будут только те, кто ценит, поддерживает и искренне радуется твоим победам.<br>
        Желаем, чтобы здоровье было крепким, как сталь, и не подводило ни на минуту.<br>
        Пусть в доме всегда царит уют, тепло и атмосфера безграничного счастья.
    </p>

    <h2 style="color: #555; margin-top: 40px;">Праздничные моменты:</h2>

    <!-- Блок с картинками -->
    <div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; margin-top: 20px;">
        <img src="https://images.unsplash.com/photo-1506197611959-b6160706e74c?w=400&q=80" 
             alt="Тёплый закат" 
             style="border-radius: 15px; box-shadow: 0 8px 15px rgba(0,0,0,0.15); width: 300px; height: 200px; object-fit: cover;">
        
        <img src="https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=400&q=80" 
             alt="Солнечные лучи" 
             style="border-radius: 15px; box-shadow: 0 8px 15px rgba(0,0,0,0.15); width: 300px; height: 200px; object-fit: cover;">
        
        <img src="https://images.unsplash.com/photo-1544995399-9f619df548b6?w=400&q=80" 
             alt="Чашка кофе и уют" 
             style="border-radius: 15px; box-shadow: 0 8px 15px rgba(0,0,0,0.15); width: 300px; height: 200px; object-fit: cover;">
    </div>

    <p style="font-size: 1.1em; max-width: 700px; margin: 40px auto;">
        Каждый день дари себе новые возможности и черпай вдохновение для подвигов.<br>
        Пусть все трудности растворяются, словно лёд в жаркий летний день.<br>
        Желаем, чтобы жизнь была наполнена яркими красками, как самый красивый закат.<br>
        Пусть сбываются не только большие цели, но и маленькие, но такие важные мечты.<br>
        Будь всегда любимым и по-настоящему счастливым.
    </p>

    <p style="font-size: 1.1em; max-width: 700px; margin: 0 auto;">
        Пусть впереди ждёт только успех, процветание и безграничные перспективы.<br>
        Пусть каждый день будет наполнен радостью, смехом и приятными сюрпризами.<br>
        Твои начинания приносят плоды, достойные самых высоких похвал.<br>
        Александр, ты заслуживаешь всего самого лучшего — и пусть это лучшее будет твоим!
    </p>

    <h1 style="color: #e74c3c; margin-top: 50px; font-size: 2em;">🎂 С ДНЁМ РОЖДЕНИЯ, АЛЕКСАНДР! Пусть этот год будет умопомрачительно прекрасным! 🎂</h1>
</body>
</html>
"""

# Сохраняем этот код во временный файл
file_name = "birthday_card.html"
with open(file_name, "w", encoding="utf-8") as f:
    f.write(html_content)

# Открываем файл в браузере
webbrowser.open('file://' + os.path.realpath(file_name))
print("Открываю праздничную открытку в браузере...")
