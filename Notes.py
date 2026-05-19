from random import randint
#from Handler import *
from Handler_text import *
from const import *
from PyQt5.QtCore import Qt,QFile,QIODevice,QTextStream,QTimer
from PyQt5 import QtGui
from PyQt5.QtWidgets import (
    QApplication,QWidget,QLabel,QVBoxLayout,QPushButton,
    QRadioButton,QHBoxLayout,QMessageBox,QListWidget,QTextEdit,QLineEdit,QInputDialog
)
class MyWindow(QWidget):

    def __init__(self,title,w = 400, h =200):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(w,h)
        #self.handler = Handler('notes.json')
        self.handler = Handler('notes.txt')

        #self.handler.write_notes(NOTES)
        self.set_styles()
        self.setUi()

    def setUi(self):
        self.note_txt = QLabel('Список заметок йоу')
        self.note_list  = QListWidget()
        self.note_list.addItems(self.handler.read_notes())
        self.note_list.itemClicked.connect(self.show_note)
        self.add_note_btn = QPushButton('add note')
        self.add_note_btn.clicked.connect(self.add_note)
        self.rem_note_btn = QPushButton('remove note')
        self.rem_note_btn.clicked.connect(self.remove_note)
        self.keep_note_btn = QPushButton('keep note')
        self.keep_note_btn.clicked.connect(self.keep_note)
        self.keep_note_btn.setObjectName('long')

        self.tag_txt = QLabel('Список тегов йоу')
        self.tag_list  = QListWidget()
        self.tag_line = QLineEdit()
        self.tag_line.setPlaceholderText('Введите тег')
        self.add_tag_btn = QPushButton('add tag')
        self.add_tag_btn.clicked.connect(self.add_tag)
        self.rem_tag_btn = QPushButton('remove tag')
        self.rem_tag_btn.clicked.connect(self.remove_tag)
        self.search_tag_btn = QPushButton(SEARCH_TXT)
        self.search_tag_btn.setObjectName('long')
        self.search_tag_btn.clicked.connect(self.search_tag)

        self.text_field = QTextEdit()

        note_line = QHBoxLayout()
        note_line.addWidget(self.add_note_btn)
        note_line.addWidget(self.rem_note_btn)
        tags_line = QHBoxLayout()
        tags_line.addWidget(self.add_tag_btn)
        tags_line.addWidget(self.rem_tag_btn)

        right_line = QVBoxLayout()
        right_line.addWidget(self.note_txt)
        right_line.addWidget(self.note_list)
        right_line.addLayout(note_line)
        right_line.addWidget(self.keep_note_btn,alignment=Qt.AlignCenter,)
        right_line.addWidget(self.tag_txt)
        right_line.addWidget(self.tag_list)
        right_line.addLayout(tags_line)
        right_line.addWidget(self.tag_line)
        right_line.addWidget(self.search_tag_btn,alignment=Qt.AlignCenter)



        
        mainLine = QHBoxLayout()
        mainLine.addWidget(self.text_field)
        mainLine.addLayout(right_line)
        self.setLayout(mainLine)

    def show_note(self):
        note = self.note_list.selectedItems()[0].text()
        notes = self.handler.read_notes()
        self.text_field.setText(notes[note][TEXT])
        self.tag_list.clear()
        self.tag_list.addItems(notes[note][TAGS])
    
    def keep_note(self):
        if self.note_list.selectedItems():
            text = self.text_field.toPlainText()
            note = self.note_list.selectedItems()[0].text()
            notes = self.handler.read_notes()
            notes[note][TEXT] = text
            self.handler.write_notes()
        else:
            self.message('Ашыпка ','Ты болван совсем?')
    def remove_note(self):
        if self.note_list.selectedItems():
            note = self.note_list.selectedItems()[0].text()
            notes = self.handler.read_notes()
            del notes [note]
            self.note_list.clear()
            self.tag_list.clear()
            self.note_list.addItems(notes)
            self.handler.write_notes()
        else:
            self.message('Не ну тут ошибиться это позор','Олух.')
    
    def add_note(self):
        note,ok = QInputDialog.getText(
            self,'Што ты хочеш ат миня?','Ни адам я тобi свайо сердечка // введи заметку*'
        )
        if ok:
            notes = self.handler.read_notes()    
            notes[note] = {TEXT:'',TAGS:[]}
            self.note_list.clear()
            self.note_list.addItems(notes)
            self.handler.write_notes()
        else:
            self.message('Пашол в попу','Тупица')

    def add_tag(self):
        if self.note_list.selectedItems():
            tag,ok = QInputDialog.getText(
                self,'Ну такое 2 раз не пройдёт','Я забiраю свайо сердешщко(еслi тегов нескiлько,пiшi чiрiз запiтую) // тег*'
            )
            if ok:
                tag=tag.strip()
                if tag:
                    note = self.note_list.selectedItems()[0].text()
                    notes = self.handler.read_notes()    
                    notes[note][TAGS] += tag.split(',')
                    self.tag_list.clear()
                    self.tag_list.addItems(notes[note][TAGS])
                    self.handler.write_notes()
            else:
                self.message('Тупiца','Ну и зочем тi сюдо тiкал тогда')
        else:
            self.message('оболтус','Заметку выбери болван')
    
    def remove_tag(self):
        if self.note_list.selectedItems():
            if self.tag_list.selectedItems():
                note = self.note_list.selectedItems()[0].text()
                tag = self.tag_list.selectedItems()[0].text()
                notes = self.handler.read_notes()
                notes[note][TAGS].remove(tag)
                self.tag_list.clear()
                self.tag_list.addItems(notes[note][TAGS])
                self.handler.write_notes()
            else:
                self.message('боже какой позор','Всему тебя учить... Тег выбери')
        else:
            self.message('Не ну тут ошибиться это позор','Олух.')
            
    def search_tag(self):
        if self.search_tag_btn.text() == SEARCH_TXT:
            tag =  self.tag_line.text().strip()
            if tag:
                filtered = self.handler.filter_notes(tag)
                self.note_list.clear()
                self.note_list.addItems(filtered)
                self.tag_list.clear()
                self.search_tag_btn.setText(IN_PROGRESS_TXT)
        elif self.search_tag_btn.text() == IN_PROGRESS_TXT:
            notes = self.handler.read_notes()    
            self.note_list.clear()
            self.note_list.addItems(notes)
            self.tag_list.clear()
            self.search_tag_btn.setText(SEARCH_TXT)



    def set_styles(self, ui_filename='style.qss', icon='sberbank-pink.jpg'):
        stream = QFile(ui_filename)
        stream.open(QIODevice.ReadOnly)
        self.setStyleSheet(QTextStream(stream).readAll())
        self.setWindowIcon(QtGui.QIcon(icon))

    def message(self,title,txt,w=2000,h=2000 ):
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(txt)
        msg.resize(w,h)
        msg.exec_()

    def click(self):
        if self.btn4.isChecked():
            self.message('BepHo!','Не верно! ')
        else:
            self.message('Нет. но..','Да.')

app = QApplication([])
app.setWindowIcon(QtGui.QIcon('sberbank-pink.jpg'))
window = MyWindow('Ета типа кводрот.')
window.show()
app.exec_()
