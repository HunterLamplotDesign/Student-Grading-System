from PyQt6.QtWidgets import QApplication, QMainWindow
from gui import Ui_MainWindow
import logic, storage

def main():
    app = QApplication([])
    window = QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(window)

    def submit():
        name = ui.nameInput.text().strip()
        attempts = ui.attemptsInput.text().strip()
        scores = ui.scoresInput.text().strip().split()

        valid, msg = logic.validate_input(name, attempts, scores)
        if not valid:
            ui.statusLabel.setText(msg)
            ui.statusLabel.setStyleSheet("color:red;")
            return

        scores_int = [int(s) for s in scores]
        grade = logic.calculate_grade(scores_int)
        storage.save_student(name, scores_int, grade)

        ui.statusLabel.setText(f"{name} got grade {grade}")
        ui.statusLabel.setStyleSheet("color:green;")

    ui.submitButton.clicked.connect(submit)

    window.show()
    app.exec()

if __name__ == "__main__":
    main()
