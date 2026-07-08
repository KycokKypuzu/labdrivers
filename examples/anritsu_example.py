from src.labdrivers.anritsu import AnritsuMS9740A
import matplotlib.pyplot as plt

#  Подключение и инициализация
osa = AnritsuMS9740A("TCPIP::192.168.21.181::INSTR")
osa.initialize()
print(f"Идентификация: {osa.identify()}")

#  Сброс к заводским настройкам
osa.reset()

#  Настройка параметров сканирования
osa.set_wl_start(1528)
osa.set_wl_stop(1564)
osa.set_wl_center(1546)
osa.set_wl_span(36)
osa.set_vbw(100)
osa.set_obw(0.2)
osa.set_sampling_points(2001)
osa.set_ref_level(20.0)
osa.enable_optical_attenuator(False)

#  Получение спектра
spectrum = osa.get_spectrum(single_sweep=True)

#  Поиск пика
osa.peak_search()
peak_wl, peak_power = osa.get_peak()
print(f"Пик: длина волны = {peak_wl:.3f} нм, мощность = {peak_power:.2f} дБм")

#  Установка маркеров
osa.set_wavelength_marker_A(peak_wl - 0.5)
osa.set_wavelength_marker_B(peak_wl + 0.5)
marker_a, marker_b = osa.get_wavelength_markers()
print(f"Маркер А: {marker_a:.3f} нм, Маркер В: {marker_b:.3f} нм")

#  Измерение общей мощности
total_power = osa.get_power()
print(f"Общая мощность: {total_power:.2f} дБм")

#  Проверка состояния аттенюатора
att_state = osa.is_optical_attenuator_enabled()
print(f"Аттенюатор: {'Включен' if att_state else 'Выключен'}")

#  Получение текущих настроек
print(f"Начальная длина волны: {osa.get_wl_start():.3f} нм")
print(f"Конечная длина волны: {osa.get_wl_stop():.3f} нм")
print(f"Центральная длина волны: {osa.get_wl_center():.3f} нм")
print(f"Span: {osa.get_wl_span():.3f} нм")
print(f"RBW: {osa.get_actual_obw():.3f} нм")
print(f"VBW: {osa.get_vbw()} Гц")
print(f"Количество точек: {osa.get_sampling_points()}")

#  Построение графика
x = spectrum.wavelengths
y = spectrum.powers
plt.figure(figsize=(12, 6))
plt.plot(spectrum.wavelengths, spectrum.powers, 'b-', linewidth=1.5)
plt.xlabel('Длина волны (нм)')
plt.ylabel('Уровень сигнала (дБм)')
plt.title('Спектр сигнала')
plt.grid(True, alpha=0.3)
plt.show()

#  Отключение
osa.disconnect()