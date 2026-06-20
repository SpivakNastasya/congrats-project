import webbrowser
import os

# Создаём HTML-страницу с коричневым фоном, картинками по бокам и работающим салютом
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Летнее поздравление для Александра</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            text-align: center;
            /* Тёплый коричнево-бежевый градиент */
            background: linear-gradient(135deg, #d4b59a 0%, #a88b77 50%, #8b5e3c 100%);
            color: #333;
            padding: 40px;
            line-height: 1.6;
            margin: 0;
            overflow-x: hidden;
        }

        h1 {
            color: #fff;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 40px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }

        /* Сетка: Картинка | Текст | Картинка */
        .layout-grid {
            display: grid;
            grid-template-columns: 1fr 2fr 1fr;
            gap: 30px;
            align-items: start;
            margin-top: 30px;
        }

        .image-card img {
            width: 100%;
            border-radius: 15px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
            display: block;
            transition: transform 0.3s;
        }

        .image-card img:hover {
            transform: scale(1.03);
        }

        .text-block p {
            font-size: 1.1rem;
            color: #444;
            margin-bottom: 20px;
            text-align: left;
        }

        .final-banner {
            margin-top: 40px;
            padding: 20px;
            background: #cdaa8f;
            border-radius: 12px;
            font-weight: bold;
            color: #5d4037;
            border: 2px solid #8b5e3c;
        }

        /* Салют */
        .firework-cluster {
            position: absolute;
            pointer-events: none;
            z-index: 1;
        }

        .spark {
            position: absolute;
            border-radius: 50%;
            opacity: 0;
            animation: spark-burst 5s ease-out infinite;
        }

        @keyframes spark-burst {
            0% {
                transform: translate(0, 0) scale(0.2);
                opacity: 1;
            }
            100% {
                transform: translate(40px, -60px) scale(1.5);
                opacity: 0;
            }
        }
    </style>
</head>
<body>

    <!-- Салют в углах -->
    <div class="firework-cluster" style="top: 10%; left: 10%;">
        <div class="spark" style="width: 8px; height: 8px; background-color: #d4af37;"></div>
        <div class="spark" style="width: 6px; height: 6px; background-color: #f5c185; animation-delay: 1s;"></div>
    </div>
    <div class="firework-cluster" style="top: 10%; right: 10%;">
        <div class="spark" style="width: 8px; height: 8px; background-color: #d4af37;"></div>
        <div class="spark" style="width: 6px; height: 6px; background-color: #f5c185; animation-delay: 1s;"></div>
    </div>
    <div class="firework-cluster" style="bottom: 10%; left: 10%;">
        <div class="spark" style="width: 8px; height: 8px; background-color: #d4af37;"></div>
        <div class="spark" style="width: 6px; height: 6px; background-color: #f5c185; animation-delay: 1s;"></div>
    </div>
    <div class="firework-cluster" style="bottom: 10%; right: 10%;">
        <div class="spark" style="width: 8px; height: 8px; background-color: #d4af37;"></div>
        <div class="spark" style="width: 6px; height: 6px; background-color: #f5c185; animation-delay: 1s;"></div>
    </div>

    <h1>Летнее поздравление для Александра!</h1>

    <div class="container">
        <p style="text-align: center; font-style: italic; color: #5d4037;">
            Александр, сегодня твой день — и пусть он станет началом самого яркого, счастливого и успешного года в твоей жизни!
        </p>

        <div class="layout-grid">
            <!-- Левая карточка (Подарок) -->
            <div class="image-card">
                <img src="https://images.unsplash.com/photo-1506197064833-090d058928d0?w=400&q=80" alt="Подарок">
            </div>

            <!-- Центральный текст -->
            <div class="text-block">
                <p>
                    Желаем, чтобы каждый твой шаг был уверенным, а каждое решение — верным. Пусть удача идёт с тобой рука об руку, не отставая ни на шаг.
                </p>
                <p>
                    Пусть работа приносит не только доход, но и искреннее удовольствие. Пусть рядом будут только те, кто ценит и поддерживает.
                </p>
                <p>
                    Желаем, чтобы здоровье было крепким, как сталь, и не подводило ни на минуту. Пусть в доме всегда царит уют и безграничное счастье.
                </p>
            </div>

            <!-- Правая карточка (Часы) -->
            <div class="image-card">
                <img src="https://images.unsplash.com/photo-1559590064-12fa60e42b5e?w=400&q=80" alt="Стильные часы">
            </div>
        </div>

        <p style="text-align: center; margin-top: 30px;">
            Пусть все твои мечты, даже самые смелые, начинают сбываться уже сегодня. Каждый день дари себе новые возможности!
        </p>

        <div class="final-banner">
            🎂 С Днём рождения, Александр! Пусть этот год будет умопомрачительно прекрасным! 🎂
        </div>
    </div>
</body>
</html>
"""

# Сохраняем файл и открываем в браузере
file_name = "greeting.html"
with open(file_name, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Файл {file_name} создан! Открываю в браузере...")
webbrowser.open(f"file://{os.path.abspath(file_name)}")
