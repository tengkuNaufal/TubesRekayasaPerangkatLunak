from PyQt5.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QLabel, 
    QVBoxLayout, 
    QWidget, 
    QPushButton
)
from PyQt5.QtCore import QUrl, pyqtSignal, QSize
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget
import sys
from src.model.Database import initDB
from src.controller.TransactionController import TransactionController
from src.view.TransactionView import TransactionView
from src.view.FormLogin import FormLogin
from src.view.ManagerDashboard import ManagerDashboard


class VideoSplashScreen(QWidget):

    videoFinished = pyqtSignal()

    def __init__(self, videoPath, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Loading...")
        
        # You can set the window flags to remove the title bar for a cleaner splash screen look
        # self.setWindowFlags(self.windowFlags() | Qt.FramelessWindowHint) 
        
        # Set a fixed size or adjust to match your video resolution
        self.setFixedSize(QSize(900, 600)) 
        self.setStyleSheet("background-color: black;") 

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)

        # 1. Video Widget: Displays the video frame
        self.videoWidget = QVideoWidget()
        self.layout.addWidget(self.videoWidget)

        # 2. Media Player: Manages playback
        self.mediaPlayer = QMediaPlayer(None, QMediaPlayer.VideoSurface)
        self.mediaPlayer.setVideoOutput(self.videoWidget)

        # 3. Set the video source
        mediaContent = QMediaContent(QUrl.fromLocalFile(videoPath))
        self.mediaPlayer.setMedia(mediaContent)

        # Connect the state change signal to check when the video is finished
        self.mediaPlayer.stateChanged.connect(self.mediaStateChanged)

    def playVideo(self):
        """Starts playing the video."""
        self.mediaPlayer.play()
        self.show()

    def mediaStateChanged(self, state):
        """Checks the media player state."""
        # QMediaPlayer.StoppedState means the video has finished playing naturally
        # A full-screen video will transition to StoppedState after completion
        if state == QMediaPlayer.StoppedState:
            self.close() # Close the splash screen window
            self.videoFinished.emit() # Emit the signal to start the main app logic

    def closeEvent(self, event):
        """Ensure the media player is stopped when the window closes."""
        self.mediaPlayer.stop()
        super().closeEvent(event)


def main():
    initDB()  # Initialize the database
    app = QApplication(sys.argv)
    
    # Set default font for the app
    font = app.font()
    font.setFamily("Segoe UI")
    font.setPointSize(10)
    app.setFont(font)

    # --- Application Logic Functions ---

    def showLogin():
        """Shows the login form."""
        def onLoginSuccess(userModel):
            showDashboard(userModel)
            
        loginView = FormLogin(onLoginSuccess)
        loginView.show()
        app.activeWindow = loginView 
        
        # Close the splash screen if it's still somehow open (safeguard)
        if splash_screen.isVisible():
            splash_screen.close()

    def showDashboard(userModel):
        """Shows the appropriate dashboard based on user role."""
        def onLogout():
            showLogin()

        window = None

        if userModel.role == "Manager":
            window = ManagerDashboard(userModel, onLogout)
        elif userModel.role == "Cashier":
            view = TransactionView(onLogout)  
            controller = TransactionController(view)
            view.show()
            app.activeWindow = view
            return
        else:
            view = TransactionView(onLogout)  
            controller = TransactionController(view)
            view.show()
            app.activeWindow = view
            return

        if window:
            window.show()
            app.activeWindow = window
            
    # --- Splash Screen Integration ---
    
    # The path to your video file
    VIDEO_PATH = "src/assets/casync_loading.mp4"
    splash_screen = VideoSplashScreen(VIDEO_PATH)

    # Connect the signal from the splash screen to the application's starting function
    splash_screen.videoFinished.connect(showLogin)
    
    # Start the video playback. This is the first window shown.
    splash_screen.playVideo() 

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()