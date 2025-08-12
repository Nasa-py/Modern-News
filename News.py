import sys
import os
import requests
from datetime import datetime
import webbrowser
from dotenv import load_dotenv
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                           QWidget, QPushButton, QLineEdit, QScrollArea, QFrame, 
                           QLabel, QProgressBar, QMessageBox, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect
from PyQt5.QtGui import QFont, QColor, QIcon

load_dotenv()

class NewsWorker(QThread):
    """Background thread for fetching news"""
    news_fetched = pyqtSignal(list)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, topic, api_key):
        super().__init__()
        self.topic = topic
        self.api_key = api_key
    
    def run(self):
        try:
            url = f"https://newsapi.org/v2/everything?q={self.topic}&language=en&sortBy=publishedAt&apiKey={self.api_key}"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if data['status'] != 'ok' or not data['articles']:
                self.error_occurred.emit("No articles found for this topic.")
            else:
                self.news_fetched.emit(data['articles'])
        except Exception as e:
            self.error_occurred.emit(f"Error fetching news: {str(e)}")

class NewsCard(QFrame):
    """Individual news article card with modern styling"""
    
    def __init__(self, article):
        super().__init__()
        self.article = article
        self.setup_ui()
        self.setup_animations()
    
    def setup_ui(self):
        self.setFixedHeight(180)
        self.setStyleSheet("""
            NewsCard {
                background-color: #ffffff;
                border-radius: 12px;
                margin: 8px;
                border: none;
            }
            NewsCard:hover {
                background-color: #f8f9fa;
            }
        """)
        
        # Add shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 16, 16, 16)
        
        # Title
        self.title_label = QLabel(self.article['title'] or 'No Title')
        self.title_label.setFont(QFont('Segoe UI', 14, QFont.DemiBold))
        self.title_label.setWordWrap(True)
        self.title_label.setMaximumHeight(60)
        self.title_label.setStyleSheet("color: #1a1a1a; line-height: 1.4;")
        
        # Source and date info
        info_layout = QHBoxLayout()
        
        source_label = QLabel(self.article['source']['name'] or 'Unknown Source')
        source_label.setFont(QFont('Segoe UI', 10))
        source_label.setStyleSheet("color: #6c757d; font-weight: 500;")
        
        # Format date
        try:
            pub_date = datetime.fromisoformat(self.article['publishedAt'].replace('Z', '+00:00'))
            date_str = pub_date.strftime('%b %d, %Y')
        except:
            date_str = 'Unknown Date'
        
        date_label = QLabel(date_str)
        date_label.setFont(QFont('Segoe UI', 10))
        date_label.setStyleSheet("color: #6c757d;")
        
        info_layout.addWidget(source_label)
        info_layout.addStretch()
        info_layout.addWidget(date_label)
        
        # Description
        description = self.article.get('description', 'No description available.')
        if description and len(description) > 150:
            description = description[:150] + '...'
        
        desc_label = QLabel(description)
        desc_label.setFont(QFont('Segoe UI', 11))
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #495057; line-height: 1.3;")
        desc_label.setMaximumHeight(50)
        
        # Read more button
        self.read_btn = QPushButton('READ ARTICLE')
        self.read_btn.setFont(QFont('Segoe UI', 10, QFont.DemiBold))
        self.read_btn.setFixedHeight(36)
        self.read_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 18px;
                padding: 8px 20px;
                font-weight: bold;
                letter-spacing: 0.5px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        self.read_btn.clicked.connect(self.open_article)
        
        layout.addWidget(self.title_label)
        layout.addLayout(info_layout)
        layout.addWidget(desc_label)
        layout.addStretch()
        
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.read_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def setup_animations(self):
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setDuration(200)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
    
    def enterEvent(self, event):
        # Subtle hover animation
        current_geometry = self.geometry()
        new_geometry = QRect(current_geometry.x(), current_geometry.y() - 2, 
                           current_geometry.width(), current_geometry.height())
        
        self.animation.setStartValue(current_geometry)
        self.animation.setEndValue(new_geometry)
        self.animation.start()
        super().enterEvent(event)
    
    def leaveEvent(self, event):
        # Return to original position
        current_geometry = self.geometry()
        new_geometry = QRect(current_geometry.x(), current_geometry.y() + 2, 
                           current_geometry.width(), current_geometry.height())
        
        self.animation.setStartValue(current_geometry)
        self.animation.setEndValue(new_geometry)
        self.animation.start()
        super().leaveEvent(event)
    
    def open_article(self):
        if self.article.get('url'):
            webbrowser.open(self.article['url'])

class ModernNewsApp(QMainWindow):
    """Main application window with modern Android-like design"""
    
    def __init__(self):
        super().__init__()
        self.api_key = os.getenv('API_Key')
        self.worker = None
        self.news_cards = []
        
        self.setup_ui()
        self.setup_styles()
        
        if not self.api_key:
            QMessageBox.warning(self, 'API Key Missing', 
                              'Please set your NewsAPI key in the .env file as API_Key=your_key_here')
    
    def setup_ui(self):
        self.setWindowTitle(' Modern News')
        self.setWindowIcon(QIcon("icon.jpeg"))
        self.setGeometry(100, 100, 450, 700)
        self.setMinimumSize(400, 600)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Search section
        search_section = self.create_search_section()
        main_layout.addWidget(search_section)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: none;
                background-color: #e9ecef;
                height: 3px;
            }
            QProgressBar::chunk {
                background-color: #007bff;
                border-radius: 1.5px;
            }
        """)
        main_layout.addWidget(self.progress_bar)
        
        # News scroll area
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #f8f9fa;
            }
            QScrollBar:vertical {
                background-color: #f8f9fa;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background-color: #ced4da;
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #adb5bd;
            }
        """)
        
        self.scroll_widget = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setSpacing(12)
        self.scroll_layout.setContentsMargins(16, 16, 16, 16)
        
        # Welcome message
        self.welcome_label = QLabel('🔍 Search for news topics above to get started!')
        self.welcome_label.setAlignment(Qt.AlignCenter)
        self.welcome_label.setFont(QFont('Segoe UI', 14))
        self.welcome_label.setStyleSheet("""
            color: #6c757d;
            padding: 60px 20px;
            background-color: transparent;
        """)
        self.scroll_layout.addWidget(self.welcome_label)
        
        self.scroll_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_widget)
        main_layout.addWidget(self.scroll_area)
    
    def create_header(self):
        header = QFrame()
        header.setFixedHeight(80)
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                          stop:0 #007bff, stop:1 #0056b3);
                border: none;
            }
        """)
        
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        
        title = QLabel('📰 Modern News')
        title.setFont(QFont('Segoe UI', 22, QFont.Bold))
        title.setStyleSheet("color: white; background: transparent;")
        
        subtitle = QLabel('Stay updated with the latest stories')
        subtitle.setFont(QFont('Segoe UI', 11))
        subtitle.setStyleSheet("color: rgba(255, 255, 255, 0.8); background: transparent;")
        
        text_layout = QVBoxLayout()
        text_layout.addWidget(title)
        text_layout.addWidget(subtitle)
        text_layout.setSpacing(4)
        
        layout.addLayout(text_layout)
        layout.addStretch()
        
        return header
    
    def create_search_section(self):
        section = QFrame()
        section.setFixedHeight(80)
        section.setStyleSheet("background-color: white; border: none;")
        
        layout = QHBoxLayout(section)
        layout.setContentsMargins(20, 16, 20, 16)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText('Search for news topics...')
        self.search_input.setFont(QFont('Segoe UI', 12))
        self.search_input.setFixedHeight(48)
        self.search_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #e9ecef;
                border-radius: 24px;
                padding: 12px 20px;
                font-size: 14px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border-color: #007bff;
                background-color: white;
            }
        """)
        self.search_input.returnPressed.connect(self.search_news)
        
        self.search_btn = QPushButton('🔍')
        self.search_btn.setFixedSize(48, 48)
        self.search_btn.setFont(QFont('Segoe UI', 16))
        self.search_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 24px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        self.search_btn.clicked.connect(self.search_news)
        
        layout.addWidget(self.search_input)
        layout.addWidget(self.search_btn)
        
        return section
    
    def setup_styles(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
        """)
    
    def search_news(self):
        topic = self.search_input.text().strip()
        if not topic:
            QMessageBox.information(self, 'Input Required', 'Please enter a topic to search for.')
            return
        
        if not self.api_key:
            QMessageBox.warning(self, 'API Key Missing', 
                              'Please set your NewsAPI key in the .env file.')
            return
        
        # Show loading state
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.search_btn.setEnabled(False)
        self.search_btn.setText('⏳')
        
        # Clear previous results
        self.clear_news_cards()
        
        # Start worker thread
        self.worker = NewsWorker(topic, self.api_key)
        self.worker.news_fetched.connect(self.display_news)
        self.worker.error_occurred.connect(self.show_error)
        self.worker.finished.connect(self.search_finished)
        self.worker.start()
    
    def display_news(self, articles):
        self.clear_news_cards()
        self.welcome_label.setVisible(False)
        
        for article in articles[:20]:  # Limit to 20 articles
            card = NewsCard(article)
            self.news_cards.append(card)
            self.scroll_layout.addWidget(card)
        
        self.scroll_layout.addStretch()
    
    def show_error(self, error_message):
        QMessageBox.warning(self, 'Error', error_message)
        self.welcome_label.setText(f'❌ {error_message}')
        self.welcome_label.setVisible(True)
    
    def search_finished(self):
        self.progress_bar.setVisible(False)
        self.search_btn.setEnabled(True)
        self.search_btn.setText('🔍')
    
    def clear_news_cards(self):
        for card in self.news_cards:
            card.deleteLater()
        self.news_cards.clear()
        self.welcome_label.setVisible(True)

def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show the main window
    window = ModernNewsApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()