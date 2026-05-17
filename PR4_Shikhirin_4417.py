import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#импортирование данных
researching_file1 = "D:\pharm.xlsx"
data1 = pd.read_excel(researching_file1, skiprows = 1) 
data1 = data1.iloc[:-2] 
print(data1)
print('-'*100)
researching_file2 = "D:\meddoc.xlsx"
data2 = pd.read_excel(researching_file2, skiprows = 1) 
data2 = data2.iloc[:-2] 
print(data2)
print('='*100)

#первая столбчатая диаграмма по данным с фармацевтами
years1 = data1["Period"]
values1 = data1["First Tooltip"]
plt.figure(figsize = (16,10))
bars1 = plt.bar(years1, values1, edgecolor = "grey", color = "blue")
plt.bar_label(bars1, padding=3)
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Годовые значения показателей количества фармацевтов на 10000 населения в России")
plt.xticks(years1, rotation = 45)
plt.legend(["Значения показателя за определённый год"])
plt.show()
#вторая столбчатая диаграмма по данным с врачами
years2 = data2["Period"]
values2 = data2["First Tooltip"]
plt.figure(figsize = (16,10))
bars2 = plt.bar(years2, values2, width = 0.8, edgecolor = "grey", color = "blue")
plt.bar_label(bars2, padding=3)
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Годовые значения показателей количества врачей на 10000 населения в России")
plt.xticks(years2, rotation = 45)
plt.legend(["Значения показателя за определённый год"])
plt.show()

#проверки на стационарность
n = n1 = n2 = len(values1)
y_sred_1 = sum(i for i in values1) / n1
y_sred_2 = sum(i for i in values2) / n2
k_values = [] #лаги
rk_values1 = [] 
rk_values2 = []
for k in range (1, 21):
    #первый ряд с фармацевтами
    chislitel1 = 0
    for t in range(n1 - k):
        chislitel1 += (values1[t] - y_sred_1) * (values1[t+k] - y_sred_1)
    znamenatel1 = 0
    for t in range(n1):
        znamenatel1 += (values1[t] - y_sred_1) ** 2
    r1 = (chislitel1 / (n1 - k)) / (znamenatel1 / n1)
    #второй ряд с врачами
    chislitel2 = 0
    for t in range(n2 - k):
        chislitel2 += (values2[t] - y_sred_2) * (values2[t+k] - y_sred_2)
    znamenatel2 = 0
    for t in range(n2):
        znamenatel2 += (values2[t] - y_sred_2) ** 2
    r2 = (chislitel2 / (n2 - k)) / (znamenatel2 / n2)

    k_values.append(k)
    rk_values1.append(r1)
    rk_values2.append(r2)
dover_lower_interval = (-1 / n) - (2 / np.sqrt(n))
dover_upper_interval = (-1 / n) + (2 / np.sqrt(n))
#первая коррелограмма по коэффициентам с фармацевтами
plt.figure(figsize = (12,6))
kor_bars1 = plt.bar(k_values, rk_values1, edgecolor = "grey", color = "blue", label = "Значение коэффициента rk при определённом лаге k")
plt.bar_label(kor_bars1, padding=3)
plt.axhline(dover_lower_interval, color = "red", label = "Доверительные интервалы")
plt.axhline(dover_upper_interval, color = "red")
plt.xlabel("Лаги k")
plt.ylabel("Значения серийных коэффициентов")
plt.title("Коррелограмма серийных автокорреляций временного ряда количества фармацевтов в России на 10000 населения")
plt.xticks(k_values, rotation = 45)
plt.legend()
plt.show()
#вторая коррелограмма по коэффициентам с врачами
plt.figure(figsize = (12,6))
kor_bars2 = plt.bar(k_values, rk_values2, edgecolor = "grey", color = "blue", label = "Значение коэффициента rk при определённом лаге k")
plt.bar_label(kor_bars2, padding=3)
plt.axhline(dover_lower_interval, color = "red", label = "Доверительные интервалы")
plt.axhline(dover_upper_interval, color = "red")
plt.xlabel("Лаги k")
plt.ylabel("Значения серийных коэффициентов")
plt.title("Коррелограмма серийных автокорреляций временного ряда количества врачей в России на 10000 населения")
plt.xticks(k_values, rotation = 45)
plt.legend()
plt.show()

#критерий дарбина-уотсона
#первый ряд с фармацевтами
dw_chisl1 = 0
for t in range(n1 - 1):
    dw_chisl1 += (values1[t+1] - values1[t]) ** 2
dw_znamen1 = 0
for t in range(n1):
    dw_znamen1 += values1[t] ** 2
dw1 = dw_chisl1 / dw_znamen1
#второй ряд с фармацевтами
dw_chisl2 = 0
for t in range(n1 - 1):
    dw_chisl2 += (values2[t+1] - values2[t]) ** 2
dw_znamen2 = 0
for t in range(n1):
    dw_znamen2 += values2[t] ** 2
dw2 = dw_chisl2 / dw_znamen2
print(f"Значение d-критерия Дарбина-Уотсона для определения характера автокорреляции для первого временного ряда с фармацевтами: {dw1}")
print(f"Значение d-критерия Дарбина-Уотсона для определения характера автокорреляции для второго временного ряда с врачами: {dw2}")
print('='*100)

#метод ирвина
irvin_crit = 1.2
#первый ряд с фармацевтами
irvin1 = []
srednekvadrat_otlonenie1 = 0
for t in range(n1):
    srednekvadrat_otlonenie1 += (values1[t] - y_sred_1) ** 2
srednekvadrat_otlonenie1 = np.sqrt(srednekvadrat_otlonenie1 / n1) 
for t in range(1, n1):
    irvin1.append(abs(values1[t] - values1[t-1]) / srednekvadrat_otlonenie1)
for i in range(len(irvin1)):
    if irvin1[i] > irvin_crit:
        print(f"Во временном ряду c фармацевтами найдены следующие аномальные уровни: Год — {years1[i+1]} значение показателя — {values1[i+1]}")
#второй ряд с врачами
irvin2 = []
srednekvadrat_otlonenie2 = 0
for t in range(n2):
    srednekvadrat_otlonenie2 += (values2[t] - y_sred_2) ** 2
srednekvadrat_otlonenie2 = np.sqrt(srednekvadrat_otlonenie2 / n2) 
for t in range(1, n2):
    irvin2.append(abs(values2[t] - values2[t-1]) / srednekvadrat_otlonenie2)
for i in range(len(irvin2)):
    if irvin2[i] > irvin_crit:
        print(f"Во временном ряду c врачами найдены следующие аномальные уровни: Год — {years2[i+1]} значение показателя — {values2[i+1]}")
print('='*100)

#метод сравнения средних
#первый ряд с фармацевтами
#первая часть
values1_1 = values1[:15]
sr_znach1_1 = sum(i for i in values1_1) / len(values1_1)
dispersia1_1 = 0
for t in range(len(values1_1)):
    dispersia1_1 += (values1_1.iloc[t] - sr_znach1_1) ** 2
dispersia1_1 = dispersia1_1 / len(values1_1)
#вторая часть
values1_2 = values1[15:]
sr_znach1_2 = sum(i for i in values1_2) / len(values1_2)
dispersia1_2 = 0
for t in range(len(values1_2)):
    dispersia1_2 += (values1_2.iloc[t] - sr_znach1_2) ** 2
dispersia1_2 = dispersia1_2 / len(values1_2)
#подсчёт критерия
tv1 = 0
tv1 = abs(sr_znach1_1 - sr_znach1_2) / dispersia1_1 * np.sqrt((len(values1_1) * len(values1_2)) / (len(values1_1) + len(values1_2)))
print(f"Значение статистики критерия для временного ряда с фармацевтами: {tv1}")
#второй ряд с врачами
#первая часть
values2_1 = values2[:15]
sr_znach2_1 = sum(i for i in values2_1) / len(values2_1)
dispersia2_1 = 0
for t in range(len(values2_1)):
    dispersia2_1 += (values2_1.iloc[t] - sr_znach2_1) ** 2
dispersia2_1 = dispersia2_1 / len(values2_1)
#вторая часть
values2_2 = values2[15:]
sr_znach2_2 = sum(i for i in values2_2) / len(values2_2)
dispersia2_2 = 0
for t in range(len(values2_2)):
    dispersia2_2 += (values2_2.iloc[t] - sr_znach2_2) ** 2
dispersia2_2 = dispersia2_2 / len(values2_2)
#подсчёт критерия
tv2 = 0
if dispersia2_1 == dispersia2_2:
    tv2 = abs(sr_znach2_1 - sr_znach2_2) / dispersia2_1 * np.sqrt((len(values2_1) * len(values2_2)) / (len(values2_1) + len(values2_2)))
else:
    tv2 = abs(sr_znach2_1 - sr_znach2_2) / (np.sqrt(dispersia2_1 / len(values2_1)) + np.sqrt(dispersia2_2 / len(values2_2)))
print(f"Значение статистики критерия для временного ряда с врачами: {tv2}")
print('='*100)

#метод фостера-стюарта
#первый ряд с фармацевтами
p1 = []
q1 = []
curr_max1 = values1[0]
curr_min1 = values1[0]
for i in range(1, n1):
    if values1[i] < curr_min1:
        p1.append(1)
        curr_min1 = values1[i]
    else:
        p1.append(0)
    if values1[i] > curr_max1:
        q1.append(1)
        curr_max1 = values1[i]
    else:
        q1.append(0)
sum_p1_q1 = 0
znamen_i_1 = 0
for i in range(len(p1)):
    sum_p1_q1 += (p1[i] - q1[i])
    znamen_i_1 += 1 / (i + 2)
znamen_i_1 = znamen_i_1 * 2
fs1 = abs(sum_p1_q1 / znamen_i_1)
print(f"Значение статистики критерия для временного ряда с фармацевтами: {fs1}")
#второй ряд с врачами
p2 = []
q2 = []
curr_max2 = values2[0]
curr_min2 = values2[0]
for i in range(1, n2):
    if values2[i] < curr_min2:
        p2.append(1)
        curr_min2 = values2[i]
    else:
        p2.append(0)
    if values2[i] > curr_max2:
        q2.append(1)
        curr_max2 = values2[i]
    else:
        q2.append(0)
sum_p2_q2 = 0
znamen_i_2 = 0
for i in range(len(p2)):
    sum_p2_q2 += (p2[i] - q2[i])
    znamen_i_2 += 1 / (i + 2)
znamen_i_2 = znamen_i_2 * 2
fs2 = abs(sum_p2_q2 / znamen_i_2)
print(f"Значение статистики критерия для временного ряда с врачами: {fs2}")
print('='*100)

#метод простой скользящей средней
m = 5
p = (m - 1) // 2
#первый ряд с фармацевтами
smooth_years1 = []
smooth_values1 = []
for i in range(p, n1 - p):
    smooth_years1.append(years1[i])
    smooth_values1.append(sum(values1[i-p : i+p+1]) / m)
plt.figure(figsize=(12,6))
plt.plot(years1, values1, color = "blue", label = "График исходного ряда фармацевтов")
plt.plot(smooth_years1, smooth_values1, color = "orange", label = "График сглаженного ряда фармацевтов")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простой скользящей средней для сглаживания временного ряда с фармацевтами")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
smooth_years2 = []
smooth_values2 = []
for i in range(p, n2 - p):
    smooth_years2.append(years2[i])
    smooth_values2.append(sum(values2[i-p : i+p+1]) / m)
plt.figure(figsize=(12,6))
plt.plot(years2, values2, color = "blue", label = "График исходного ряда врачей")
plt.plot(smooth_years2, smooth_values2, color = "orange", label = "График сглаженного ряда врачей")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простой скользящей средней для сглаживания временного ряда с врачами")
plt.legend()
plt.grid()
plt.show()
#восстановление крайних элементов
g = m
#первый ряд с фармацевтами
delta_y_start1 = (smooth_values1[g-1] - smooth_values1[0]) / (g - 1)
y_1993_1 = smooth_values1[0] - delta_y_start1
y_1992_1 = y_1993_1 - delta_y_start1
delta_y_end1 = (smooth_values1[-1] - smooth_values1[-g]) / (g - 1)
y_2019_1 = smooth_values1[-1] + delta_y_end1
y_2020_1 = y_2019_1 + delta_y_end1
full_smooth_values1 = [y_1992_1, y_1993_1] + smooth_values1 + [y_2019_1, y_2020_1]
plt.figure(figsize=(12,6))
plt.plot(years1, values1, color = "blue", label = "График исходного ряда фармацевтов")
plt.plot(smooth_years1, smooth_values1, color = "orange", label = "График сглаженного ряда фармацевтов", linewidth = 5)
plt.plot(years1, full_smooth_values1, color = "black", label = "График сглаженного ряда фармацевтов с восстановленными крайними элементами")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Восстановление крайних элементов после метода простой скользящей средней для сглаживания временного ряда с фармацевтами")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
delta_y_start2 = (smooth_values2[g-1] - smooth_values2[0]) / (g - 1)
y_1993_2 = smooth_values2[0] - delta_y_start2
y_1992_2 = y_1993_2 - delta_y_start2
delta_y_end2 = (smooth_values2[-1] - smooth_values2[-g]) / (g - 1)
y_2019_2 = smooth_values2[-1] + delta_y_end2
y_2020_2 = y_2019_2 + delta_y_end2
full_smooth_values2 = [y_1992_2, y_1993_2] + smooth_values2 + [y_2019_2, y_2020_2]
plt.figure(figsize=(12,6))
plt.plot(years2, values2, color = "blue", label = "График исходного ряда врачей")
plt.plot(smooth_years2, smooth_values2, color = "orange", label = "График сглаженного ряда врачей", linewidth = 5)
plt.plot(years2, full_smooth_values2, color = "black", label = "График сглаженного ряда врачей с восстановленными крайними элементами")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Восстановление крайних элементов после метода простой скользящей средней для сглаживания временного ряда с врачами")
plt.legend()
plt.grid()
plt.show()

#метод характеристик прироста
#первый ряд с фармацевтами
u_1_1 = []
u_1_1_years = years1[1:-1]
for t in range(1, len(full_smooth_values1) - 1):
    u_t = (full_smooth_values1[t+1] - full_smooth_values1[t-1]) / 2
    u_1_1.append(u_t)
u_1_2 = []
u_1_2_years = u_1_1_years[1:-1]
for t in range(1, len(u_1_1) - 1):
    u_t = (u_1_1[t+1] - u_1_1[t-1]) / 2
    u_1_2.append(u_t)
u_smooth_del1 = []
years_u_smooth_del1 = []
log_u1 = []
years_log_u1 = []
log_u_smooth_del1 = []
years_log_u_smooth_del1 = []
log_u_smooth_2_del1 = []
years_log_u_smooth_2_del1 = []
for i in range(len(u_1_1)):
    u_t = u_1_1[i]
    y_t = full_smooth_values1[i+1]
    if u_t <= 0 or y_t <= 0:
        continue
    u_smooth_del1.append(u_t / y_t)
    years_u_smooth_del1.append(u_1_1_years.iloc[i])
    log_u1.append(np.log(u_t))
    years_log_u1.append(u_1_1_years.iloc[i])
    log_u_smooth_del1.append(np.log(u_t / y_t))
    years_log_u_smooth_del1.append(u_1_1_years.iloc[i])
    log_u_smooth_2_del1.append(np.log(u_t / (y_t ** 2)))
    years_log_u_smooth_2_del1.append(u_1_1_years.iloc[i])
plt.figure(figsize=(12,6))
plt.plot(u_1_1_years, u_1_1, color = "blue", label = "График показателя u_t")
plt.plot(u_1_2_years, u_1_2, color = "orange", label = "График показателя (u_t)^2")
plt.plot(years_u_smooth_del1, u_smooth_del1, color = "red", label = "График показателя u_t / y_t")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменения u_t, (u_t)^2 и u_t / y_t во временном ряду с фармацевтами")
plt.legend()
plt.grid()
plt.show()
plt.figure(figsize=(12,6))
plt.plot(years_log_u1, log_u1, color = "yellow", label = "График показателя log(u_t)")
plt.plot(years_log_u_smooth_del1, log_u_smooth_del1, color = "black", label = "График показателя log(u_t / y_t)")
plt.plot(years_log_u_smooth_2_del1, log_u_smooth_2_del1, color = "green", label = "График показателя log(u_t / (y_t)^2)")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменения log(u_t), log(u_t / y_t) и log(u_t / (y_t)^2 во временном ряду с фармацевтами")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
u_2_1 = []
u_2_1_years = years2[1:-1]
for t in range(1, len(full_smooth_values2) - 1):
    u_t = (full_smooth_values2[t+1] - full_smooth_values2[t-1]) / 2
    u_2_1.append(u_t)
u_2_2 = []
u_2_2_years = u_2_1_years[1:-1]
for t in range(1, len(u_2_1) - 1):
    u_t = (u_2_1[t+1] - u_2_1[t-1]) / 2
    u_2_2.append(u_t)
u_smooth_del2 = []
years_u_smooth_del2 = []
log_u2 = []
years_log_u2 = []
log_u_smooth_del2 = []
years_log_u_smooth_del2 = []
log_u_smooth_2_del2 = []
years_log_u_smooth_2_del2 = []
for i in range(len(u_2_1)):
    u_t = u_2_1[i]
    y_t = full_smooth_values2[i+1]
    if u_t <= 0 or y_t <= 0:
        continue
    u_smooth_del2.append(u_t / y_t)
    years_u_smooth_del2.append(u_2_1_years.iloc[i])
    log_u2.append(np.log(u_t))
    years_log_u2.append(u_2_1_years.iloc[i])
    log_u_smooth_del2.append(np.log(u_t / y_t))
    years_log_u_smooth_del2.append(u_2_1_years.iloc[i])
    log_u_smooth_2_del2.append(np.log(u_t / (y_t ** 2)))
    years_log_u_smooth_2_del2.append(u_2_1_years.iloc[i])
plt.figure(figsize=(12,6))
plt.plot(u_2_1_years, u_2_1, color = "blue", label = "График показателя u_t")
plt.plot(u_2_2_years, u_2_2, color = "orange", label = "График показателя (u_t)^2")
plt.plot(years_u_smooth_del2, u_smooth_del2, color = "red", label = "График показателя u_t / y_t")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменения u_t, (u_t)^2 и u_t / y_t во временном ряду с врачами")
plt.legend()
plt.grid()
plt.show()
plt.figure(figsize=(12,6))
plt.plot(years_log_u2, log_u2, color = "yellow", label = "График показателя log(u_t)")
plt.plot(years_log_u_smooth_del2, log_u_smooth_del2, color = "black", label = "График показателя log(u_t / y_t)")
plt.plot(years_log_u_smooth_2_del2, log_u_smooth_2_del2, color = "green", label = "График показателя log(u_t / (y_t)^2)")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменения log(u_t), log(u_t / y_t) и log(u_t / (y_t)^2 во временном ряду с врачами")
plt.legend()
plt.grid()
plt.show()

#метод наименьших квадратов
#первый ряд с фармацевтами
t1 = []
for i in range(1, len(values1) + 1):
    t1.append(i)
t1 = np.array(t1)
parameters1 = np.polyfit(t1, values1, 2)
a_2_1, a_1_1, a_0_1 = parameters1
y_t_1 = a_0_1 + a_1_1 * t1 + a_2_1 * (t1 ** 2)
plt.figure(figsize=(12,6))
plt.plot(years1, values1, color = "blue", label="График, описывающий исходные данные временного ряда фармацевтов")
plt.plot(years1, y_t_1, color = "orange", label="Модель полинома второго порядка для временного ряда фармацевтов")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Линия тренда временного ряда с фармацевтами на основе модели полинома второго порядка")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
t2 = []
for i in range(1, len(values2) + 1):
    t2.append(i)
t2 = np.array(t2)
parameters2 = np.polyfit(t2, values2, 2)
a_2_2, a_1_2, a_0_2 = parameters2
y_t_2 = a_0_2 + a_1_2 * t2 + a_2_2 * (t2 ** 2)
plt.figure(figsize=(12,6))
plt.plot(years2, values2, color = "blue", label="График, описывающий исходные данные временного ряда врачей")
plt.plot(years2, y_t_2, color = "orange", label="Модель полинома второго порядка для временного ряда врачей")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Линия тренда временного ряда с врачами на основе модели полинома второго порядка")
plt.legend()
plt.grid()
plt.show()

#расчёт коэффициента детерминации
#первый ряд с фармацевтами
dispersia_calc1 = 0
for i in range(len(y_t_1)):
    dispersia_calc1 += (y_t_1[i] - y_sred_1) ** 2
dispersia_calc1 = dispersia_calc1 / len(y_t_1)
dispersia_fact1 = 0
for i in range(len(values1)):
    dispersia_fact1 += (values1[i] - y_sred_1) ** 2 
dispersia_fact1 = dispersia_fact1 / n1
r1 = dispersia_calc1 / dispersia_fact1
print(f"Коэффициент детерминации для временного ряда с фармацевтами: {r1}")
#второй ряд с врачами
dispersia_calc2 = 0
for i in range(len(y_t_2)):
    dispersia_calc2 += (y_t_2[i] - y_sred_2) ** 2
dispersia_calc2 = dispersia_calc2 / len(y_t_2)
dispersia_fact2 = 0
for i in range(len(values2)):
    dispersia_fact2 += (values2[i] - y_sred_2) ** 2 
dispersia_fact2 = dispersia_fact2 / n2
r2 = dispersia_calc2 / dispersia_fact2
print(f"Коэффициент детерминации для временного ряда с врачами: {r2}")
print('='*100)

#вычисление остаточной компоненты 
#первый ряд с фармацевтами
r_t1 = []
for i in range(len(values1)):
    r_t1.append(values1[i] - y_t_1[i])
plt.figure(figsize=(12,6))
plt.plot(years1, r_t1, color = "blue")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменение значения остаточной компоненты временного ряда фармацевтов")
plt.legend(["Значение остаточной компоненты в определённый год"])
plt.grid()
plt.show()
#второй ряд с врачами
r_t2 = []
for i in range(len(values2)):
    r_t2.append(values2[i] - y_t_2[i])
plt.figure(figsize=(12,6))
plt.plot(years2, r_t2, color = "blue")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Изменение значения остаточной компоненты временного ряда врачей")
plt.legend(["Значение остаточной компоненты в определённый год"])
plt.grid()
plt.show()

#критерий серий
#первый ряд с фармацевтами
r_t_var1 = sorted(r_t1)
mediana1 = np.median(r_t_var1)
signs1 = []
for i in range(len(r_t1)):
    if r_t1[i] > mediana1:
        signs1.append("+")
    elif r_t1[i] < mediana1:
        signs1.append("-")
N1 = 1
K1 = 1
curr1 = 1
for i in range(1, len(signs1)):
    if signs1[i] == signs1[i-1]:
        curr1 += 1
    else:
        N1 += 1
        if curr1 > K1:
            K1 = curr1
        curr1 = 1
if curr1 > K1:
    K1 = curr1
sravnenie_K1 = 3.3 * (np.log10(len(r_t_var1)) + 1)
sravnenie_N1 = 0.5 * (len(r_t_var1) + 1 - 1.96 * np.sqrt(len(r_t_var1) - 1))
itog_K1 = True if K1 < sravnenie_K1 else False
itog_N1 = True if N1 > sravnenie_N1 else False
total_itog1 = True if itog_N1 and itog_K1 else False
print("Временной ряд с фармацевтами")
print(f"Значение N = {N1}")
print(f"Значение K = {K1}")
print(f"Значение сравнимого с N = {sravnenie_N1}")
print(f"Значение сравнимого с K = {sravnenie_K1}")
print(f"При N = {N1} и K = {K1} проверка = {total_itog1}")
print('='*100)
#второй ряд с врачами
r_t_var2 = sorted(r_t2)
mediana2 = np.median(r_t_var2)
signs2 = []
for i in range(len(r_t2)):
    if r_t2[i] > mediana2:
        signs2.append("+")
    elif r_t2[i] < mediana2:
        signs2.append("-")
N2 = 1
K2 = 1
curr2 = 1
for i in range(1, len(signs2)):
    if signs2[i] == signs2[i-1]:
        curr2 += 1
    else:
        N2 += 1
        if curr2 > K2:
            K2 = curr2
        curr2 = 1
if curr2 > K2:
    K2 = curr2
sravnenie_K2 = 3.3 * (np.log10(len(r_t_var2)) + 1)
sravnenie_N2 = 0.5 * (len(r_t_var2) + 1 - 1.96 * np.sqrt(len(r_t_var2) - 1))
itog_K2 = True if K2 < sravnenie_K2 else False
itog_N2 = True if N2 > sravnenie_N2 else False
total_itog2 = True if itog_N2 and itog_K2 else False
print("Временной ряд с врачами")
print(f"Значение N = {N2}")
print(f"Значение K = {K2}")
print(f"Значение сравнимого с N = {sravnenie_N2}")
print(f"Значение сравнимого с K = {sravnenie_K2}")
print(f"При N = {N2} и K = {K2} проверка = {total_itog2}")
print('='*100)

#критерий пиков
#первый ряд с фармацевтами 
chislo_povorotnyx1 = 0
for i in range(1, len(r_t1) - 1):
    if (r_t1[i] > r_t1[i-1] and r_t1[i] > r_t1[i+1]) or (r_t1[i] < r_t1[i-1] and r_t1[i] < r_t1[i+1]):
        chislo_povorotnyx1 += 1
matozhidanie_povorotnyx1 = (2 / 3) * (n1 - 2)
dispersia_povorotnyx1 = (16 * n1 - 29) / 90
sravnenie_povorotnyx1 = True if chislo_povorotnyx1 > (matozhidanie_povorotnyx1 - 1.96 * dispersia_povorotnyx1) else False
print("Временной ряд с фармацевтами")
print(f"При количестве поворотных точек p = {chislo_povorotnyx1} матожидании = {matozhidanie_povorotnyx1} и дисперсии = {dispersia_povorotnyx1} проверка = {sravnenie_povorotnyx1}")
print('='*100)
#второй ряд с врачами   
chislo_povorotnyx2 = 0
for i in range(1, len(r_t2) - 1):
    if (r_t2[i] > r_t2[i-1] and r_t2[i] > r_t2[i+1]) or (r_t2[i] < r_t2[i-1] and r_t2[i] < r_t2[i+1]):
        chislo_povorotnyx2 += 1
matozhidanie_povorotnyx2 = (2 / 3) * (n2 - 2)
dispersia_povorotnyx2 = (16 * n2 - 29) / 90
sravnenie_povorotnyx2 = True if chislo_povorotnyx2 > (matozhidanie_povorotnyx2 - 1.96 * dispersia_povorotnyx2) else False
print("Временной ряд с врачами")
print(f"При количестве поворотных точек p = {chislo_povorotnyx2} матожидании = {matozhidanie_povorotnyx2} и дисперсии = {dispersia_povorotnyx2} проверка = {sravnenie_povorotnyx2}")
print('='*100)

#критерий асимметрии и эксцесса
#первый ряд с фармацевтами
summa_ostatocnhyx2_1 = 0
summa_ostatocnhyx3_1 = 0
summa_ostatocnhyx4_1 = 0
for i in range(len(r_t1)):
    summa_ostatocnhyx2_1 += r_t1[i] ** 2
    summa_ostatocnhyx3_1 += r_t1[i] ** 3
    summa_ostatocnhyx4_1 += r_t1[i] ** 4
A_ostatocnhyx2_1 = (summa_ostatocnhyx2_1 / len(r_t1)) ** (-3 / 2)
A_ostatocnhyx3_1 = summa_ostatocnhyx3_1 / len(r_t1)
A1 = A_ostatocnhyx2_1 * A_ostatocnhyx3_1
srednekvadrat_otlonenieA1 = np.sqrt((6 * (len(r_t1) - 2)) / ((len(r_t1) + 1) * (len(r_t1) + 3)))
E_ostatocnhyx2_1 = (summa_ostatocnhyx2_1 / len(r_t1)) ** (-2)
E_ostatocnhyx4_1 = summa_ostatocnhyx4_1 / len(r_t1)
E1 = E_ostatocnhyx2_1 * E_ostatocnhyx4_1
srednekvadrat_otlonenieE1 = np.sqrt((24 * len(r_t1) * (len(r_t1) - 2) * (len(r_t1) - 3)) / (((len(r_t1) + 1) ** 2) * (len(r_t1) + 3) * (len(r_t1) + 5)))
proverkaA1 = True if abs(A1) < 1.5 * srednekvadrat_otlonenieA1 else False
proverkaE1 = True if abs(E1 + (6 / (len(r_t1) + 1))) < 1.5 * srednekvadrat_otlonenieE1 else False
proverkaA1E1 = True if proverkaA1 and proverkaE1 else False
print("Временной ряд с фармацевтами")
print(f"Коэффициент асимметрии A = {A1}")
print(f"Коэффициент эксцесса E = {E1}")
print(f"Среднеквадратическое отклонение коэффициента асимметрии A = {srednekvadrat_otlonenieA1}")
print(f"Среднеквадратическое отклонение коэффициента эксцесса E = {srednekvadrat_otlonenieE1}")
print(f"При коэффициенте асимметрии A = {A1} и коэффициенте эксцесса E = {E1} проверка = {proverkaA1E1}")
print('='*100)
#второй ряд с врачами
summa_ostatocnhyx2_2 = 0
summa_ostatocnhyx3_2 = 0
summa_ostatocnhyx4_2 = 0
for i in range(len(r_t2)):
    summa_ostatocnhyx2_2 += r_t2[i] ** 2
    summa_ostatocnhyx3_2 += r_t2[i] ** 3
    summa_ostatocnhyx4_2 += r_t2[i] ** 4
A_ostatocnhyx2_2 = (summa_ostatocnhyx2_2 / len(r_t2)) ** (-3 / 2)
A_ostatocnhyx3_2 = summa_ostatocnhyx3_2 / len(r_t2)
A2 = A_ostatocnhyx2_2 * A_ostatocnhyx3_2
srednekvadrat_otlonenieA2 = np.sqrt((6 * (len(r_t2) - 2)) / ((len(r_t2) + 1) * (len(r_t2) + 3)))
E_ostatocnhyx2_2 = (summa_ostatocnhyx2_2 / len(r_t2)) ** (-2)
E_ostatocnhyx4_2 = summa_ostatocnhyx4_2 / len(r_t2)
E2 = E_ostatocnhyx2_2 * E_ostatocnhyx4_2
srednekvadrat_otlonenieE2 = np.sqrt((24 * len(r_t2) * (len(r_t2) - 2) * (len(r_t2) - 3)) / (((len(r_t2) + 1) ** 2) * (len(r_t2) + 3) * (len(r_t2) + 5)))
proverkaA2 = True if abs(A2) < 1.5 * srednekvadrat_otlonenieA2 else False
proverkaE2 = True if abs(E2 + (6 / (len(r_t2) + 1))) < 1.5 * srednekvadrat_otlonenieE2 else False
proverkaA2E2 = True if proverkaA2 and proverkaE2 else False
print("Временной ряд с врачами")
print(f"Коэффициент асимметрии A = {A2}")
print(f"Коэффициент эксцесса E = {E2}")
print(f"Среднеквадратическое отклонение коэффициента асимметрии A = {srednekvadrat_otlonenieA2}")
print(f"Среднеквадратическое отклонение коэффициента эксцесса E = {srednekvadrat_otlonenieE2}")
print(f"При коэффициенте асимметрии A = {A2} и коэффициенте эксцесса E = {E2} проверка = {proverkaA2E2}")
print('='*100)

#rs-критерий
Z_RS_lower = 3.47
Z_RS_upper = 4.89
#первый ряд с фармацевтами
razmah1 = max(r_t1) - min(r_t1)
srednekvadrat_otlonenieRS1 = 0
for i in range(len(r_t1)):
    srednekvadrat_otlonenieRS1 += r_t1[i] ** 2
srednekvadrat_otlonenieRS1 = np.sqrt(srednekvadrat_otlonenieRS1 / (len(r_t1) - 1))
Z_RS1 = razmah1 / srednekvadrat_otlonenieRS1
proverkaRS1 = True if Z_RS_lower < Z_RS1 < Z_RS_upper else False
print("Временной ряд с фармацевтами")
print(f"При рассчитанном значении RS-критерия Z_RS = {Z_RS1} проверка = {proverkaRS1}")
print('='*100)
#второй ряд с врачами
razmah2 = max(r_t2) - min(r_t2)
srednekvadrat_otlonenieRS2 = 0
for i in range(len(r_t2)):
    srednekvadrat_otlonenieRS2 += r_t2[i] ** 2
srednekvadrat_otlonenieRS2 = np.sqrt(srednekvadrat_otlonenieRS2 / (len(r_t2) - 1))
Z_RS2 = razmah2 / srednekvadrat_otlonenieRS2
proverkaRS2 = True if Z_RS_lower < Z_RS2 < Z_RS_upper else False
print("Временной ряд с врачами")
print(f"При рассчитанном значении RS-критерия Z_RS = {Z_RS2} проверка = {proverkaRS2}")
print('='*100)

#t-критерий Стъюдента
t_student = 2.7633
#первый ряд с фармацевтами
r_matozhidanie1 = sum(i for i in r_t1) / len(r_t1)
srednekvadrat_otlonenie_student1 = 0
for i in range(len(r_t1)):
    srednekvadrat_otlonenie_student1 += r_t1[i] ** 2
srednekvadrat_otlonenie_student1 = np.sqrt(srednekvadrat_otlonenie_student1 / (len(r_t1) - 1))
t_student1 = r_matozhidanie1 / srednekvadrat_otlonenie_student1
proverka_student1 = True if t_student1 < t_student else False
print("Временной ряд с фармацевтами")
print(f"При рассчитанном значении статистики критерия Стъюдента t = {t_student1} проверка = {proverka_student1}")
print('='*100)
#второй ряд с врачами
r_matozhidanie2 = sum(i for i in r_t2) / len(r_t2)
srednekvadrat_otlonenie_student2 = 0
for i in range(len(r_t2)):
    srednekvadrat_otlonenie_student2 += r_t2[i] ** 2
srednekvadrat_otlonenie_student2 = np.sqrt(srednekvadrat_otlonenie_student2 / (len(r_t2) - 1))
t_student2 = r_matozhidanie2 / srednekvadrat_otlonenie_student2
proverka_student2 = True if t_student2 < t_student else False
print("Временной ряд с врачами")
print(f"При рассчитанном значении статистики критерия Стъюдента t = {t_student2} проверка = {proverka_student2}")
print('='*100)

#d-критерий дарбина-уотсона
darbin_watson_lower = 0.988
darbin_watson_upper = 1.418
#первый ряд с фармацевтами
darbin_warson_chislitel1 = 0
for i in range(1, len(r_t1)):
    darbin_warson_chislitel1 += (r_t1[i] - r_t1[i-1]) ** 2
darbin_watson_znamenatel1 = 0
for i in range(len(r_t1)):
    darbin_watson_znamenatel1 += r_t1[i] ** 2
darbin_watson1 = darbin_warson_chislitel1 / darbin_watson_znamenatel1
new_darbin_watson1 = 0
if darbin_watson1 < 2:
    new_darbin_watson1 = darbin_watson1
elif darbin_watson1 > 2:
    new_darbin_watson1 = 4 - darbin_watson1
proverka_darbin_watson1 = 0
if new_darbin_watson1 > darbin_watson_upper:
    proverka_darbin_watson1 = True
elif new_darbin_watson1 < darbin_watson_lower:
    proverka_darbin_watson1 = False
elif darbin_watson_lower < new_darbin_watson1 < darbin_watson_upper:
    proverka_darbin_watson1 = "Требует доп. исследований"
print("Временной ряд с фармацевтами")
print(f"При рассчитанном значении статистики d-критерия Дарбина-Уотсона dw = {new_darbin_watson1} проверка = {proverka_darbin_watson1}")
print('='*100)
#второй ряд с врачами
darbin_warson_chislitel2 = 0
for i in range(1, len(r_t2)):
    darbin_warson_chislitel2 += (r_t2[i] - r_t2[i-1]) ** 2
darbin_watson_znamenatel2 = 0
for i in range(len(r_t2)):
    darbin_watson_znamenatel2 += r_t2[i] ** 2
darbin_watson2 = darbin_warson_chislitel2 / darbin_watson_znamenatel2
new_darbin_watson2 = 0
if darbin_watson2 < 2:
    new_darbin_watson2 = darbin_watson2
elif darbin_watson2 > 2:
    new_darbin_watson2 = 4 - darbin_watson2
proverka_darbin_watson2 = 0
if new_darbin_watson2 > darbin_watson_upper:
    proverka_darbin_watson2 = True
elif new_darbin_watson2 < darbin_watson_lower:
    proverka_darbin_watson2 = False
elif darbin_watson_lower < new_darbin_watson2 < darbin_watson_upper:
    proverka_darbin_watson2 = "Требует дополнительных исследований"
print("Временной ряд с врачами")
print(f"При рассчитанном значении статистики d-критерия Дарбина-Уотсона dw = {new_darbin_watson2} проверка = {proverka_darbin_watson2}")

#метод простого экспоненциального сглаживания
#первый ряд с фармацевтами
exp_smooth_values1_a1 = [values1[0]]
for i in range(1, n1):
    exp_smooth_values1_a1.append(0.1 * values1[i] + (1 - 0.1) * exp_smooth_values1_a1[i-1])
exp_smooth_values1_a2 = [values1[0]]
for i in range(1, n1):
    exp_smooth_values1_a2.append(0.5 * values1[i] + (1 - 0.5) * exp_smooth_values1_a2[i-1])
exp_smooth_values1_a3 = [values1[0]]
for i in range(1, n1):
    exp_smooth_values1_a3.append(0.9 * values1[i] + (1 - 0.9) * exp_smooth_values1_a3[i-1])
plt.figure(figsize=(12,6))
plt.plot(years1, values1, color = "blue", label = "Исходный временной ряд с фармацевтами")
plt.plot(years1, exp_smooth_values1_a1, color = "orange", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.1")
plt.plot(years1, exp_smooth_values1_a2, color = "green", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.5")
plt.plot(years1, exp_smooth_values1_a3, color = "red", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.9")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простого экспоненциального сглаживания для временного ряда с фармацевтами")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
exp_smooth_values2_a1 = [values2[0]]
for i in range(1, n2):
    exp_smooth_values2_a1.append(0.1 * values2[i] + (1 - 0.1) * exp_smooth_values2_a1[i-1])
exp_smooth_values2_a2 = [values2[0]]
for i in range(1, n2):
    exp_smooth_values2_a2.append(0.5 * values2[i] + (1 - 0.5) * exp_smooth_values2_a2[i-1])
exp_smooth_values2_a3 = [values2[0]]
for i in range(1, n2):
    exp_smooth_values2_a3.append(0.9 * values2[i] + (1 - 0.9) * exp_smooth_values2_a3[i-1])
plt.figure(figsize=(12,6))
plt.plot(years2, values2, color = "blue", label = "Исходный временной ряд с врачами")
plt.plot(years2, exp_smooth_values2_a1, color = "orange", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.1")
plt.plot(years2, exp_smooth_values2_a2, color = "green", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.5")
plt.plot(years2, exp_smooth_values2_a3, color = "red", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.9")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простого экспоненциального сглаживания для временного ряда с врачами")
plt.legend()
plt.grid()
plt.show()

#метод простого экспоненциального сглаживания с a=0.3
#первый ряд с фармацевтами
exp_smooth_values1_a = [values1[0]]
for i in range(1, n1):
    exp_smooth_values1_a.append(0.3 * values1[i] + (1 - 0.3) * exp_smooth_values1_a[i-1])
plt.figure(figsize=(12,6))
plt.plot(years1, values1, color = "blue", label = "Исходный временной ряд с фармацевтами")
plt.plot(years1, exp_smooth_values1_a, color = "black", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.3")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простого экспоненциального сглаживания (только с a=0.3) для временного ряда с фармацевтами")
plt.legend()
plt.grid()
plt.show()
#второй ряд с врачами
exp_smooth_values2_a = [values2[0]]
for i in range(1, n2):
    exp_smooth_values2_a.append(0.3 * values2[i] + (1 - 0.3) * exp_smooth_values2_a[i-1])
plt.figure(figsize=(12,6))
plt.plot(years2, values2, color = "blue", label = "Исходный временной ряд с врачами")
plt.plot(years2, exp_smooth_values2_a, color = "black", label = "Сглаженный временной ряд методом простого экспоненциального сглаживания при a=0.3")
plt.xlabel("Годы")
plt.ylabel("Значения показателей")
plt.title("Применение метода простого экспоненциального сглаживания (только с a=0.3) для временного ряда с врачами")
plt.legend()
plt.grid()
plt.show()