import cv2
import config
from alarm import AlarmSistemi
from detector import YorgunlukTespitEdici

def main():
    tespit_edici = YorgunlukTespitEdici()
    alarm = AlarmSistemi()
    cap = cv2.VideoCapture(0)
    kapali_kare_sayaci = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        ortalama_ear, sol_goz, sag_goz = tespit_edici.analiz_et(frame)

        if ortalama_ear is not None:
            # Göz noktalarını çiz
            for nokta in sol_goz + sag_goz:
                cv2.circle(frame, nokta, 2, (0, 255, 0), -1)

            # Yorgunluk kontrolü
            if ortalama_ear < config.EAR_ESIK:
                kapali_kare_sayaci += 1
                if kapali_kare_sayaci >= config.KARE_ESIK:
                    cv2.rectangle(frame, (0, 0), (w, h), (0, 0, 255), 10)
                    cv2.putText(frame, "UYARI! YORGUNLUK TESPIT EDILDI!", (40, h - 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)
                    alarm.cal()
            else:
                kapali_kare_sayaci = 0

            # Bilgi ekranı
            renk = (0, 0, 255) if kapali_kare_sayaci >= config.KARE_ESIK else (255, 255, 255)
            cv2.putText(frame, f"EAR: {ortalama_ear:.2f}", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, renk, 2)
            cv2.putText(frame, f"Kapali Kare: {kapali_kare_sayaci}", (30, 90),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, renk, 2)

        cv2.imshow("Yorgunluk ve Dikkat Takip Sistemi", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC ile çıkış
            break

    cap.release()
    cv2.destroyAllWindows()
    alarm.kapat()

if __name__ == "__main__":
    main()