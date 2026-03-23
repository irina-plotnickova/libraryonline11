import sys
import sqlite3

from PyQt5 import uic, QtGui, QtCore
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidgetItem


class MydWidget(QMainWindow):
    def __init__(self):
        super().__init__()

        self.connection = sqlite3.connect("PyQT project")

        uic.loadUi('start.ui', self)
        self.pushButton.clicked.connect(self.start)

        self.pushButton.setStyleSheet("background-color: yellow")

        pixmap = QPixmap('fon.png')
        self.label.setPixmap(pixmap)

        self.abc = ['А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ё', 'Ж', 'З',
                    'И', 'Й', 'К', 'Л', 'М', 'Н', 'О', 'П', 'Р',
                    'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ',
                    'Ы', 'Э', 'Ю', 'Я']

    def start(self):
        uic.loadUi('started.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.white)
        self.setPalette(p)

        self.pixmap = QPixmap("fon.png")
        self.label_2.setPixmap(self.pixmap)

        self.pushButton.setStyleSheet("background-color: orange")
        self.pushButton_2.setStyleSheet("background-color: orange")
        self.pushButton_3.setStyleSheet("background-color: orange")

        self.pushButton.clicked.connect(self.get_book)
        self.pushButton_2.clicked.connect(self.add_book)
        self.pushButton_3.clicked.connect(self.lists)

    def get_book(self):
        uic.loadUi('get_book.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.green)
        self.setPalette(p)

        self.pushButton.setStyleSheet("background-color: yellow")
        self.pushButton_2.setStyleSheet("background-color: yellow")

        self.pushButton.clicked.connect(self.get_book_run)
        self.pushButton_2.clicked.connect(lambda: self.start())

    def get_book_run(self):
        cur = self.connection.cursor()

        readers = cur.execute('''SELECT Reader FROM Readers''').fetchall()
        readers_list = []

        for elem in readers:
            readers_list.append(elem[0])

        books = cur.execute('''SELECT Book FROM Books''').fetchall()
        books_list = []

        for elem in books:
            books_list.append(elem[0])

        if self.lineEdit.text() in readers_list and self.lineEdit_2.text() in books_list:
            try:
                result = 'INSERT INTO Takedbooks(Reader,Book) VALUES (?,?)'
                cur.execute(result, (self.lineEdit.text(), self.lineEdit_2.text()))

                self.connection.commit()

                cur.close()
            except sqlite3.Error as error:
                self.label_7.setText('Ошибка при работе с SQLite', error)
            finally:
                if self.connection:
                    self.label_7.setText('Успешно')
        else:
            self.label_7.setText('Неверный ввод')

        self.pushButton_2.clicked.connect(lambda: self.start())

    def add_book(self):
        uic.loadUi('add_book.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.green)
        self.setPalette(p)

        self.pushButton.setStyleSheet("background-color: yellow")
        self.pushButton_2.setStyleSheet("background-color: yellow")

        self.pushButton.clicked.connect(self.add_book_run)
        self.pushButton_2.clicked.connect(lambda: self.start())

    def add_book_run(self):
        cur = self.connection.cursor()

        self.name = self.lineEdit.text()
        self.author = self.lineEdit_2.text()

        if self.name != '' and self.author != '' and \
                self.author[0] in self.abc and self.author[2] in self.abc \
                and self.author[1] == '.' and self.author[3] == '.' and \
                self.author[4] == ' ' and self.author[5] in self.abc:
            self.new_book = self.name + '-' + self.author
            try:
                result = 'INSERT INTO Books(Book) VALUES (?)'
                cur.execute(result, (self.new_book,))

                self.connection.commit()

                cur.close()
            except sqlite3.Error as error:
                self.label_4.setText('Ошибка при работе с SQLite', error)
            finally:
                if self.connection:
                    self.label_4.setText('Успешно')
        else:
            self.label_4.setText('Неверный ввод')

        self.pushButton_2.clicked.connect(lambda: self.start())

    def lists(self):
        uic.loadUi('lists.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.green)
        self.setPalette(p)

        self.pushButton.setStyleSheet("background-color: yellow")
        self.pushButton_2.setStyleSheet("background-color: yellow")
        self.pushButton_3.setStyleSheet("background-color: yellow")

        self.pushButton.clicked.connect(self.books_and_readers)
        self.pushButton_2.clicked.connect(self.taked_books)
        self.pushButton_3.clicked.connect(self.add_reader)

    def books_and_readers(self):
        cur = self.connection.cursor()

        uic.loadUi('books_and_readers.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.white)
        self.setPalette(p)

        self.pushButton.setStyleSheet("background-color: yellow")

        rowcount1 = cur.execute('''SELECT COUNT(*) FROM Books''').fetchone()[0]
        self.tableWidget.setRowCount(rowcount1)
        self.tableWidget.setColumnCount(1)

        books = cur.execute('''SELECT Book FROM Books''').fetchall()
        count1 = 0
        for book in books:
            self.tableWidget.setItem(count1, 0, QTableWidgetItem(book[0]))
            count1 += 1

        rowcount2 = cur.execute('''SELECT COUNT(*) FROM Readers''').fetchone()[0]
        self.tableWidget_2.setRowCount(rowcount2)
        self.tableWidget_2.setColumnCount(1)
        # self.tableWidget_2.setHorizontalHeaderLabels('Читатели')
        readers = cur.execute('''SELECT Reader FROM Readers''').fetchall()
        count2 = 0
        for reader in readers:
            self.tableWidget_2.setItem(count2, 0, QTableWidgetItem(reader[0]))
            count2 += 1

        cur.close()

        self.pushButton.clicked.connect(lambda: self.start())

    def taked_books(self):
        cur = self.connection.cursor()

        uic.loadUi('readers_and_takedbooks.ui', self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QtCore.Qt.white)
        self.setPalette(p)

        self.pushButton.setStyleSheet("background-color: yellow")

        rowcount = cur.execute('''SELECT COUNT(*) FROM Takedbooks''').fetchone()[0]
        self.tableWidget.setRowCount(rowcount)
        self.tableWidget.setColumnCount(2)

        self.tableWidget.setHorizontalHeaderLabels(["Читатель", "Книги на руках"])

        table = cur.execute('''SELECT Reader, Book FROM Takedbooks''').fetchall()

        count = 0

        for cort in table:
            self.tableWidget.setItem(count, 0, QTableWidgetItem(cort[0]))
            self.tableWidget.setItem(count, 1, QTableWidgetItem(cort[1]))
            count += 1

        cur.close()

        self.pushButton.clicked.connect(lambda: self.start())

    def add_reader(self):
        uic.loadUi('add_reader.ui', self)

        self.pushButton.setStyleSheet("background-color: yellow")
        self.pushButton_2.setStyleSheet("background-color: yellow")

        self.pushButton.clicked.connect(self.add_reader_run)
        self.pushButton_2.clicked.connect(lambda: self.start())

    def add_reader_run(self):
        f = self.lineEdit.text()
        i = self.lineEdit_2.text()[0]
        o = self.lineEdit_3.text()[0]
        if f != '' and i != '' and o != '':
            if i in self.abc and o in self.abc and f[0] in self.abc:
                fio = i + '.' + o + '.' + ' ' + f
                try:
                    cur = self.connection.cursor()

                    result = 'INSERT INTO Readers(Reader) VALUES (?)'
                    cur.execute(result, (fio,))

                    self.connection.commit()

                    cur.close()
                except sqlite3.Error as error:
                    self.label_5.setText('Ошибка при работе с SQLite', error)
                finally:
                    if self.connection:
                        self.label_5.setText('Успешно')
        else:
            self.label_5.setText('Неверный ввод')

        self.pushButton_2.clicked.connect(lambda: self.start())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MydWidget()
    ex.show()
    sys.exit(app.exec_())
