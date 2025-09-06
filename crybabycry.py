from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QSlider, QLabel, QSizePolicy, QHBoxLayout, QRadioButton, QButtonGroup, QLineEdit
from PyQt6.QtGui import QPainter, QColor, QPen, QPixmap, QIntValidator
from PyQt6.QtCore import Qt
from PyQt6.QtCore import QRect
import sys
import numpy
import matplotlib
matplotlib.use("QtAgg")
from matplotlib import pyplot

class Colors():
    def __init__(self):
        self.Neons = [
            QColor(57, 255, 20),    # Neon Green
            QColor(0, 255, 255),    # Neon Cyan
            QColor(255, 0, 255),    # Neon Magenta
            QColor(255, 255, 0),    # Neon Yellow
            QColor(255, 0, 0),      # Neon Red
            QColor(0, 255, 0),      # Neon Lime
            QColor(0, 128, 255),    # Neon Blue
            QColor(255, 105, 180),  # Neon Pink
            QColor(255, 165, 0),    # Neon Orange
            QColor(138, 43, 226),   # Neon Purple
            QColor(0, 255, 127),    # Neon Spring Green
            QColor(0, 191, 255),    # Neon Deep Sky Blue
            QColor(255, 20, 147),   # Neon Deep Pink
            QColor(255, 140, 0),    # Neon Dark Orange
            QColor(64, 224, 208),   # Neon Turquoise
            QColor(127, 255, 0)     # Neon Chartreuse
]
        self.black = QColor(0, 0, 0)
        self.white = QColor(255, 255, 255)
    def nextColorIndex(self,Index):
        if (Index != len(self.Neons)-1):
            Index += 1
            return Index
        else:
            return 0

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initWindow()
    def initWindow(self):
        self.setWindowTitle("Percolation Setup")
        self.CentralWidget=CentralWidget(self)
        self.setCentralWidget(self.CentralWidget)
        self.show()

class CentralWidget(QWidget):

    def __init__(self,parent):
        super().__init__(parent)
        self.initWindow()
    def initWindow(self):
        CentraWidget=QWidget()
        layout=QVBoxLayout()
        self.PopUpWindow=None

        self.PercolationTypeLabel=QLabel("Select Percolation Type:")
        self.PercolationTypeLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.PercolationTypeLabel)

        self.Toggle=QWidget()
        ToggleLayout = QHBoxLayout(self.Toggle)
        self.Group = QButtonGroup(self.Toggle)
        self.Group.setExclusive(True)
        SiteOption = QRadioButton("Site Perocolation")
        BondOption = QRadioButton("Bond Percolation")
        ToggleLayout.addWidget(SiteOption)
        ToggleLayout.addWidget(BondOption)
        self.Group.addButton(SiteOption)
        self.Group.addButton(BondOption)
        BondOption.setChecked(True)
        layout.addWidget(self.Toggle)


        self.ColsLabel = QLabel("Number of Columns:")
        self.ColsLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.ColsLabel)

        self.ColsLineEdit = QLineEdit("160")
        self.ColsLineEdit.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.ColsLineEdit.setValidator(QIntValidator(0, 170))
        layout.addWidget(self.ColsLineEdit)

        self.RowsLabel = QLabel("Number of Rows:")
        self.RowsLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.RowsLabel)

        self.RowsLineEdit = QLineEdit("80")
        self.RowsLineEdit.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.RowsLineEdit.setValidator(QIntValidator(0, 90))
        layout.addWidget(self.RowsLineEdit)

        self.ProbabilityLabel=QLabel("Probability:")
        self.ProbabilityLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.ProbabilityLabel)

        self.slider = QSlider(Qt.Orientation.Horizontal)  
        self.slider.setMinimum(0)   
        self.slider.setMaximum(100) 
        self.slider.setValue(50)     
        self.slider.setTickInterval(1)
        layout.addWidget(self.slider)

        self.ProbabilityValueLabel = QLabel("50")
        self.ProbabilityValueLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ProbabilityValueLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.slider.valueChanged.connect(lambda: self.ProbabilityValueLabel.setText("0." + str(self.slider.value())))
        layout.addWidget(self.ProbabilityValueLabel)

        self.ShowButton=QPushButton("Show Percolation")
        self.ShowButton.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.ShowButton.clicked.connect(self.ShowButtonClicked)
        layout.addWidget(self.ShowButton)

        self.AnalyticSmothnessLabel = QLabel("Analytic Smothness:")
        self.AnalyticSmothnessLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.AnalyticSmothnessLabel)

        self.AnalyticSmothnessLineEdit = QLineEdit("0.02")
        self.AnalyticSmothnessLineEdit.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.AnalyticSmothnessLineEdit)

        self.AnalyticPrecsionLabel = QLabel("Analytic Precision:")
        self.AnalyticPrecsionLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        layout.addWidget(self.AnalyticPrecsionLabel)

        self.AnalyticPrecsionLineEdit = QLineEdit("10")
        self.AnalyticPrecsionLineEdit.setSizePolicy(QSizePolicy.Policy.Preferred,QSizePolicy.Policy.Fixed)
        self.AnalyticPrecsionLineEdit.setValidator(QIntValidator(0, 10))
        layout.addWidget(self.AnalyticPrecsionLineEdit)

        self.AnalyticButton=QPushButton("Show Analytic Steps")
        self.AnalyticButton.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.AnalyticButton.clicked.connect(self.AnylticButtonClicked)
        layout.addWidget(self.AnalyticButton)

        self.AnylticLoadingLabel = QLabel("Note: Analytic Calculation may take a while")
        self.AnylticLoadingLabel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self.AnylticLoadingLabel.setAlignment(Qt.AlignmentFlag.AlignJustify)
        layout.addWidget(self.AnylticLoadingLabel)

        self.setLayout(layout)
        self.show()

    def ShowButtonClicked(self):
        Rows=int(self.RowsLineEdit.text())
        Cols=int(self.ColsLineEdit.text())
        sys.setrecursionlimit(Rows*Cols)
        checked = self.Group.checkedButton()
        if checked.text() == "Bond Percolation":
            self.PopUpWindow=BondPercolationWindow(10,Rows,Cols,self.slider.value()/100)
        else:
            self.PopUpWindow=SitePercolationWindow(12,Rows,Cols,self.slider.value()/100)
        self.PopUpWindow.show()
        self.PopUpWindow.raise_()
        self.PopUpWindow.activateWindow()

    def AnylticButtonClicked(self):
        checked = self.Group.checkedButton()
        if checked.text() == "Bond Percolation":
            bond=True
        else:
            bond=False
        Rows=int(self.RowsLineEdit.text())
        Cols=int(self.ColsLineEdit.text())
        sys.setrecursionlimit(Rows*Cols)
        Smothness=float(self.AnalyticSmothnessLineEdit.text())
        NumberOfAttempts=int(self.AnalyticPrecsionLineEdit.text())
        x= numpy.arange(0, 1.01, Smothness)
        loadingSteps=(1/Smothness)/2+2
        loadingValues=numpy.arange(1, loadingSteps+0.1)/loadingSteps
        k=0
        self.AnylticLoadingLabel.setText("")
        y=[]
        for value in x:
            count=0
            for i in range (NumberOfAttempts):
                if bond:
                    percolation=BondPercolationCalculations(value,Rows,Cols)
                else:
                    percolation=SitePercolationCalculations(value,Rows,Cols)
                if percolation.judgePercolation():
                        count+=1
            if value>loadingValues[k]:
                self.AnylticLoadingLabel.setText(self.AnylticLoadingLabel.text()+"*")
                self.AnylticLoadingLabel.repaint()
                k+=1
            y.append(count/NumberOfAttempts)
        
        fig=pyplot.figure("Analytic Graphics",figsize=((1/Smothness)/1.5, 6))
        if bond:
            pyplot.xlabel('Bond Probability')
            pyplot.title('Correlation between Probability and Bond Percolation')
        else:
            pyplot.xlabel('Site Probability')
            pyplot.title('Correlation between Probability and Site Percolation')
        pyplot.xticks(numpy.arange(0, 1.01, 0.02),rotation=45)
        pyplot.ylabel('Probability of Percolation')
        pyplot.ylim(0, max(y))
        pyplot.xlim(0, 1)
        pyplot.step(x,y, where='post', marker='o')
        pyplot.grid(True)
        pyplot.show()
        self.AnylticLoadingLabel.setText("Note: Analytic Calculation may take a while")
        
class PercolationWindow(QWidget):

    def __init__(self,SquareSize,Rows,Cols,probability):
        super().__init__()
        self.initUI(SquareSize,Rows,Cols,probability)

    def initUI(self,SquareSize,Rows,Cols,probability):
        self.SquareSize=SquareSize
        self.Walls=int (self.SquareSize/10)
        self.Rows=Rows
        self.Cols=Cols
        self.Probability=probability
        self.Colors=Colors()
        self.show()
    
    def paintEvent(self,event):
        painter = QPainter(self)
        painter.drawPixmap(self.rect(), self.PercolationPixmap)
        painter.end()

    def resizeEvent(self, event):
        width = event.size().width()
        height = event.size().height()
        if width / height > self.AspectRatio:
            width = int(height * self.AspectRatio)
        else:
            height = int(width / self.AspectRatio)
        self.resize(width,height)

class BondPercolationCalculations():
    
    def __init__(self,probability,Rows,Cols):
        self.Rows=Rows
        self.Cols=Cols
        self.Probability=probability
        self.Grid = numpy.zeros((Rows+Rows-1,Cols), dtype=bool)
        self.Visited=numpy.zeros((Rows,Cols), dtype=bool)
        self.generateBonds()
        #self.judgePercolation()
        self.Precolates=False

    def generateBonds(self):
        for i in range(self.Rows+self.Rows-1):
            for j in range(self.Cols):
                if numpy.random.rand() < self.Probability:
                    self.Grid[i][j] = True
        return 

    def judgePercolation(self):
        for i in range(self.Rows):
            if not self.Visited[i][0]:
                if(self.judgePercolationBacktrack(i,0)):
                    break
        return self.Precolates

    def judgePercolationBacktrack(self,i,j):
        if j==self.Cols-1:
            self.Precolates=True
            return True
        if self.Visited[i][j]:
            return False
        self.Visited[i][j]=True
        if (i!=0 and self.Grid[2*i-1][j]):
            self.judgePercolationBacktrack(i-1,j)
        if (i!=self.Rows-1 and self.Grid[2*i+1][j]):
            self.judgePercolationBacktrack(i+1,j)
        if (j!=0 and self.Grid[2*i][j-1]):
            self.judgePercolationBacktrack(i,j-1)
        if (j!=self.Cols-1 and self.Grid[2*i][j]):
            self.judgePercolationBacktrack(i,j+1)
        return False

class BondPercolationWindow(PercolationWindow):

    def __init__(self,SquareSize,Rows,Cols,probability):
        super().__init__(SquareSize,Rows,Cols,probability)
        self.initBondUI()

    def initBondUI(self):
        self.PercolationCalculations=BondPercolationCalculations(self.Probability,self.Rows,self.Cols)
        self.generateColorsFromBonds()
        self.AspectRatio=(self.Cols*(self.SquareSize+self.Walls))/(self.Rows*(self.SquareSize+self.Walls))
        self.setWindowTitle("Bond Percolation Display")
        self.setMinimumSize(self.Cols*(self.SquareSize+self.Walls),self.Rows*(self.SquareSize+self.Walls))
        self.paintBondPercolation()
        self.show()

    def generateColorsFromBonds(self):
        self.SquareColors = numpy.zeros((self.Rows,self.Cols), dtype=int)
        self.SquaresVisited = numpy.zeros((self.Rows,self.Cols), dtype=bool)
        self.ColorIndex=0
        for i in range(self.Rows):
            for j in range(self.Cols):
                if (not self.SquaresVisited[i][j]):
                    self.solveSquare(i,j,self.ColorIndex)
                    self.ColorIndex=self.Colors.nextColorIndex(self.ColorIndex)
                
    def solveSquare(self,i,j,ColorIndex):
        if self.SquaresVisited[i][j]:
            return 
        self.SquaresVisited[i][j]=True
        self.SquareColors[i][j]=ColorIndex
        if (i!=0 and self.PercolationCalculations.Grid[2*i-1][j]):
            self.solveSquare(i-1,j,ColorIndex)
        if (i!=self.Rows-1 and self.PercolationCalculations.Grid[2*i+1][j]):
            self.solveSquare(i+1,j,ColorIndex)
        if (j!=0 and self.PercolationCalculations.Grid[2*i][j-1]):
            self.solveSquare(i,j-1,ColorIndex)
        if (j!=self.Cols-1 and self.PercolationCalculations.Grid[2*i][j]):
            self.solveSquare(i,j+1,ColorIndex)

    def paintBondPercolation(self):
        self.PercolationPixmap = QPixmap(self.minimumSize())
        self.PercolationPixmap.fill(self.Colors.black) 
        painter = QPainter(self.PercolationPixmap)
        pen = QPen(Qt.PenStyle.NoPen)
        painter.setPen(pen)
        for i in range(self.Rows):   
            for j in range(self.Cols):
                painter.setBrush(self.Colors.Neons[self.SquareColors[i][j]])
                painter.drawRect(QRect(j*(self.SquareSize+self.Walls),i*(self.SquareSize+self.Walls),(self.SquareSize+self.Walls),(self.SquareSize+self.Walls)))
                if (j!=0 and not self.PercolationCalculations.Grid[2*i][j-1]==1):
                    painter.setBrush(self.Colors.black)
                    painter.drawRect(QRect(j*(self.SquareSize+self.Walls)-self.Walls,i*(self.SquareSize+self.Walls)-self.Walls,self.Walls,self.SquareSize+2*self.Walls))
                if (i!=0 and not self.PercolationCalculations.Grid[2*(i-1)+1][j]==1):
                    painter.setBrush(self.Colors.black)
                    painter.drawRect(QRect(j*(self.SquareSize+self.Walls),i*(self.SquareSize+self.Walls)-self.Walls,self.SquareSize+self.Walls,self.Walls))
        painter.end()    

class SitePercolationCalculations():

    def __init__(self,probability,Rows,Cols):
        self.Rows=Rows
        self.Cols=Cols
        self.Probability=probability
        self.Sites = numpy.zeros((Rows,Cols), dtype=bool)
        self.Visited=numpy.zeros((Rows,Cols), dtype=bool)
        self.generateSites()
        #self.judgePercolation()
        self.Precolates=False

    def generateSites(self):
        for i in range(self.Rows):
            for j in range(self.Cols):
                if numpy.random.rand() < self.Probability:
                    self.Sites[i][j] = True
        return 

    def judgePercolation(self):
        for i in range(self.Rows):
            if not self.Visited[i][0]:
                if(self.judgePercolationBacktrack(i,0)):
                    break
        return self.Precolates

    def judgePercolationBacktrack(self,i,j):
        if j==self.Cols-1:
            self.Precolates=True
            return True
        if self.Visited[i][j] or not self.Sites[i][j]:
            return False
        self.Visited[i][j]=True
        if (i!=0):
            self.judgePercolationBacktrack(i-1,j)
        if (i!=self.Rows-1):
            self.judgePercolationBacktrack(i+1,j)
        if (j!=0):
            self.judgePercolationBacktrack(i,j-1)
        if (j!=self.Cols-1):
            self.judgePercolationBacktrack(i,j+1)
        return False

class SitePercolationWindow(PercolationWindow):
        
        def __init__(self,SquareSize,Rows,Cols,probability):
            super().__init__(SquareSize,Rows,Cols,probability)
            self.initSiteUI()

        def initSiteUI(self):
            self.CircleSize=self.SquareSize-(self.Walls+1)*2
            self.PercolationCalculations=SitePercolationCalculations(self.Probability,self.Rows,self.Cols)
            self.generateColorsFromSites()
            self.setWindowTitle("Site Percolation Display")
            self.setMinimumSize(self.Cols*(self.SquareSize),self.Rows*(self.SquareSize))
            self.AspectRatio=(self.Cols*(self.SquareSize))/(self.Rows*(self.SquareSize))
            self.paintSitePercolation()
            self.show()

        def generateColorsFromSites(self):
            self.SquareColors = numpy.zeros((self.Rows,self.Cols), dtype=int)
            self.SquaresVisited = numpy.zeros((self.Rows,self.Cols), dtype=bool)
            self.ColorIndex=0
            for i in range(self.Rows):
                for j in range(self.Cols):
                    if (not self.SquaresVisited[i][j] and self.PercolationCalculations.Sites[i][j]):
                        self.solveSquare(i,j,self.ColorIndex)
                        self.ColorIndex=self.Colors.nextColorIndex(self.ColorIndex)

        def solveSquare(self,i,j,ColorIndex):
            if self.SquaresVisited[i][j] or not self.PercolationCalculations.Sites[i][j]:
                return 
            self.SquaresVisited[i][j]=True
            self.SquareColors[i][j]=ColorIndex
            if (i!=0 and self.PercolationCalculations.Sites[i-1][j]):
                self.solveSquare(i-1,j,ColorIndex)
            if (i!=self.Rows-1 and self.PercolationCalculations.Sites[i+1][j]):
                self.solveSquare(i+1,j,ColorIndex)
            if (j!=0 and self.PercolationCalculations.Sites[i][j-1]):
                self.solveSquare(i,j-1,ColorIndex)
            if (j!=self.Cols-1 and self.PercolationCalculations.Sites[i][j+1]):
                self.solveSquare(i,j+1,ColorIndex)
        
        def paintSitePercolation(self):
            self.PercolationPixmap = QPixmap(self.minimumSize())
            self.PercolationPixmap.fill(self.Colors.black) 
            painter = QPainter(self.PercolationPixmap)
            pen = QPen(Qt.PenStyle.NoPen)
            painter.setPen(pen)
            for i in range(self.Rows):   
                for j in range(self.Cols):
                    if self.PercolationCalculations.Sites[i][j]:
                        painter.setBrush(self.Colors.Neons[self.SquareColors[i][j]])
                        painter.drawEllipse(QRect(j*(self.SquareSize)+self.Walls,i*(self.SquareSize)+self.Walls,self.CircleSize,self.CircleSize))
            painter.end()


App=QApplication([])
window=Window()
App.exec()
    
