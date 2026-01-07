from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse as urlparse
import os


class SimpleWebApp(BaseHTTPRequestHandler):

    def do_GET(self):
        """Обработка GET-запросов для разных страниц"""
        path = self.path

        # Если запрос статического файла (Bootstrap CSS)
        if path.startswith('/static/'):
            self.serve_static_file(path)
            return

        # Определяем, какую страницу показывать
        pages = {
            '/': 'templates/index.html',
            '/index': 'templates/index.html',
            '/catalog': 'templates/catalog.html',
            '/category': 'templates/category.html',
            '/contacts': 'templates/contacts.html',
        }

        # Получаем путь к файлу
        file_path = pages.get(path)

        if file_path:
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            # Чтение HTML-файла с помощью open()
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    html_content = file.read()
                self.wfile.write(html_content.encode('utf-8'))
            except FileNotFoundError:
                error_msg = "<h1>Страница не найдена</h1><p>Пожалуйста, перейдите на <a href='/'>главную страницу</a>.</p>"
                self.wfile.write(error_msg.encode('utf-8'))
        else:
            # Перенаправляем на главную для несуществующих страниц
            self.send_response(302)
            self.send_header('Location', '/')
            self.end_headers()

    def serve_static_file(self, path):
        """Обслуживание статических файлов (Bootstrap CSS)"""
        try:
            # Убираем первый слеш
            file_path = '.' + path

            with open(file_path, 'rb') as file:
                content = file.read()

            self.send_response(200)
            self.send_header('Content-type', 'text/css')
            self.end_headers()
            self.wfile.write(content)

        except FileNotFoundError:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write("CSS файл не найден".encode('utf-8'))

    def do_POST(self):
        """Обработка POST-запросов (дополнительное задание)"""
        # Получаем данные формы
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)

        # Парсим данные
        parsed_data = urlparse.parse_qs(post_data.decode('utf-8'))

        # Выводим в консоль (дополнительное задание)
        print("=" * 60)
        print("🔄 ПОЛУЧЕН POST-ЗАПРОС С ФОРМЫ КОНТАКТОВ")
        print("=" * 60)
        print("📋 ДАННЫЕ ФОРМЫ:")
        for key, value in parsed_data.items():
            print(f"   {key}: {value[0]}")
        print("=" * 60)
        print("✅ Данные успешно сохранены в консоли сервера")
        print("=" * 60)

        # Возвращаем страницу контактов с сообщением об успехе
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        try:
            with open('templates/contacts.html', 'r', encoding='utf-8') as file:
                html_content = file.read()

            # Добавляем сообщение об успешной отправке на русском
            success_msg = """
            <div class="container">
                <div class="alert alert-success alert-dismissible fade show mt-3" role="alert">
                    <strong>✅ Ваше сообщение успешно отправлено!</strong><br>
                    Спасибо за обращение. Наши специалисты свяжутся с вами в течение 24 часов.<br>
                    <small>Данные формы были выведены в консоль сервера для обработки.</small>
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            </div>
            """
            # Находим где вставить сообщение (после навигации)
            if '<div class="container">' in html_content:
                html_content = html_content.replace('<div class="container">', success_msg + '<div class="container">')

            self.wfile.write(html_content.encode('utf-8'))
        except FileNotFoundError:
            error_msg = "<h1>Страница контактов не найдена</h1><p>Пожалуйста, обратитесь к администратору.</p>"
            self.wfile.write(error_msg.encode('utf-8'))

    def log_message(self, format, *args):
        """Отключаем стандартное логирование в консоль"""
        pass


def run_server():
    """Запуск сервера"""
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, SimpleWebApp)

    print("=" * 60)
    print("🚀 ВЕБ-ПРИЛОЖЕНИЕ ЗАПУЩЕНО!")
    print("=" * 60)
    print("🌐 Ссылка для доступа: http://localhost:8000")
    print("=" * 60)
    print("🛑 Для остановки сервера нажмите: Ctrl+C")
    print("=" * 60)

    httpd.serve_forever()


if __name__ == '__main__':
    run_server()