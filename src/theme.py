from __future__ import annotations


def app_stylesheet() -> str:
    return """
* {
  font-family: "Segoe UI", "Inter", "Arial";
  font-size: 11pt;
}

QMainWindow {
  background: #0b1220;
}

QTabWidget::pane {
  border: 1px solid #1e2a44;
  border-radius: 12px;
  background: #0f1a2e;
  margin-top: 6px;
}

QTabBar::tab {
  background: #0f1a2e;
  color: #cbd5e1;
  padding: 10px 14px;
  border: 1px solid #1e2a44;
  border-bottom: none;
  border-top-left-radius: 10px;
  border-top-right-radius: 10px;
  margin-right: 6px;
}

QTabBar::tab:selected {
  background: #12213b;
  color: #e5e7eb;
  border-color: #2b3b62;
}

QTabBar::tab:hover:!selected {
  background: #101f37;
}

QGroupBox {
  border: 1px solid #223155;
  border-radius: 12px;
  margin-top: 14px;
  padding: 12px;
  background: rgba(255,255,255,0.02);
  color: #e5e7eb;
}

QGroupBox::title {
  subcontrol-origin: margin;
  left: 12px;
  padding: 0 6px;
  color: #a5b4fc;
  font-weight: 600;
}

QLabel {
  color: #e5e7eb;
}

QLabel#statusLabel {
  color: #cbd5e1;
  background: rgba(255,255,255,0.03);
  border: 1px solid #223155;
  border-radius: 10px;
  padding: 10px 12px;
}

QLineEdit, QSpinBox, QComboBox {
  background: #0b1427;
  color: #e5e7eb;
  border: 1px solid #223155;
  border-radius: 10px;
  padding: 8px 10px;
}

QComboBox {
  padding-right: 34px; /* room for arrow area */
}

QComboBox#levelCombo {
  font-weight: 700;
}

QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
  border-color: #4f46e5;
}

QComboBox::drop-down {
  width: 34px;
  border-left: 1px solid #223155;
  border-top-right-radius: 10px;
  border-bottom-right-radius: 10px;
  background: rgba(255,255,255,0.03);
}

QComboBox::drop-down:hover {
  background: rgba(255,255,255,0.06);
}

QComboBox::down-arrow {
  width: 10px;
  height: 10px;
}

QComboBox QAbstractItemView {
  background: #0b1427;
  color: #e5e7eb;
  border: 1px solid #223155;
  selection-background-color: #243a6b;
}

QPushButton {
  background: #1f2a44;
  color: #e5e7eb;
  border: 1px solid #2b3b62;
  border-radius: 10px;
  padding: 8px 12px;
  font-weight: 600;
}

QPushButton:hover {
  background: #243254;
}

QPushButton:pressed {
  background: #18223a;
}

QPushButton:disabled {
  background: rgba(31,42,68,0.35);
  color: rgba(229,231,235,0.55);
  border-color: rgba(43,59,98,0.35);
}

QPushButton#tttCell {
  background: #0b1427;
  border: 1px solid #223155;
  border-radius: 14px;
  font-size: 26pt;
  font-weight: 800;
  padding: 0px;
  min-width: 92px;
  min-height: 92px;
}

QPushButton#tttCell:hover:!disabled {
  border-color: #4f46e5;
  background: #0d1830;
}

QPushButton#tttCell[mark="X"] {
  color: #60a5fa;
  border-color: rgba(96,165,250,0.55);
}

QPushButton#tttCell[mark="O"] {
  color: #f59e0b;
  border-color: rgba(245,158,11,0.55);
}
"""
