# -*- coding: utf-8 -*-
"""
Created on Sat Nov 29 09:15:52 2025

@author: Admin
"""


import sys
import cv2
import numpy as np
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QPushButton, 
                             QFileDialog, QVBoxLayout, QHBoxLayout, QWidget)
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import Qt

class DIPEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 DIP Editor - Computer Knowledge with Ganesh")
        self.setGeometry(100, 100, 1200, 600)
        
        # Original and processed image labels
        self.original_label = QLabel("Load an image to start!")
        self.processed_label = QLabel("Processed image will appear here")
        self.original_label.setFixedSize(500, 500)
        self.processed_label.setFixedSize(500, 500)
        self.original_label.setStyleSheet("border: 2px solid blue; border-radius: 10px;")
        self.processed_label.setStyleSheet("border: 2px solid green; border-radius: 10px;")
        self.original_label.setAlignment(Qt.AlignCenter)
        self.processed_label.setAlignment(Qt.AlignCenter)
        
        # Buttons
        self.load_btn = QPushButton("📁 Load Image")
        self.gray_btn = QPushButton("🖤 Grayscale")
        self.blur_btn = QPushButton("😵 Blur")
        self.edge_btn = QPushButton("🔍 Edges")
        self.save_btn = QPushButton("💾 Save Processed")
        
        self.load_btn.clicked.connect(self.load_image)
        self.gray_btn.clicked.connect(lambda: self.process_image(cv2.COLOR_BGR2GRAY, "Grayscale"))
        self.blur_btn.clicked.connect(lambda: self.process_image(self.apply_blur, "Blur"))
        self.edge_btn.clicked.connect(lambda: self.process_image(self.apply_edges, "Edges"))
        self.save_btn.clicked.connect(self.save_image)
        
        # Layout
        btn_layout = QVBoxLayout()
        btn_layout.addWidget(self.load_btn)
        btn_layout.addWidget(self.gray_btn)
        btn_layout.addWidget(self.blur_btn)
        btn_layout.addWidget(self.edge_btn)
        btn_layout.addWidget(self.save_btn)
        btn_layout.addStretch()
        
        main_layout = QHBoxLayout()
        main_layout.addWidget(self.original_label)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.processed_label)
        
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)
        
        self.original_img = None
        self.processed_img = None
    
    def load_image(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Load Image", "", 
                                                 "Images (*.png *.jpg *.jpeg *.bmp)")
        if filename:
            self.original_img = cv2.imread(filename)
            self.display_image(self.original_img, self.original_label)
    
    def process_image(self, func, name):
        if self.original_img is None:
            return
        self.processed_img = func(self.original_img.copy())
        self.display_image(self.processed_img, self.processed_label)
    
    def apply_blur(self, img):
        return cv2.GaussianBlur(img, (15, 15), 0)
    
    def apply_edges(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return cv2.Canny(gray, 100, 200)
    
    def display_image(self, img, label):
        if img is None:
            return
        if len(img.shape) == 2:  # Grayscale or edges
            img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        else:
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w = img.shape[:2]
        bytes_per_line = 3 * w
        q_img = QImage(img_rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(q_img).scaled(label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label.setPixmap(pixmap)
    
    def save_image(self):
        if self.processed_img is None:
            return
        filename, _ = QFileDialog.getSaveFileName(self, "Save Image", "", "PNG (*.png);;JPEG (*.jpg)")
        if filename:
            cv2.imwrite(filename, self.processed_img)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DIPEditor()
    window.show()
    sys.exit(app.exec_())
