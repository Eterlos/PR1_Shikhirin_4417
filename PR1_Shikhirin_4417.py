import pandas as p
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import seaborn as s

researching_file = "D:\data.xlsx"
data = p.read_excel(researching_file, skiprows = 1) #удаление ненужной первой заголовочной строки таблицы
data = data.drop(data.columns[1], axis = 1) #удаление ненужного столбца с годом
data = data.iloc[:-2] #удаление ненужных последних строк таблицы
print(data)

#первая гистограмма с распределением данных
values1 = data.iloc[:,1]
intervals1 = [0.01, 3.1, 6.2, 9.3, 12.4, 15.5, 18.6, 21.7, 24.8]
plt.figure(figsize = (12,6))
num1, intervals_array1, patches1 = plt.hist(values1, bins = intervals1, edgecolor = "grey", color = "blue")
plt.bar_label(patches1, padding = 3)
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Число стран")
plt.title("Распределение количества фармацевтов на 10000 населения по странам")
plt.xticks(intervals1, rotation = 45)
plt.legend(["Число стран с показателем количества фармацевтов из соответствующего интервала"])
plt.show()

#вторая гистограмма с плотностью распределения данных
values2 = data.iloc[:,1]
intervals2 = [0.0, 3.1, 6.2, 9.3, 12.4, 15.5, 18.6, 21.7, 24.8]
plt.figure(figsize = (12,6))
plt.hist(values2, bins = intervals2, edgecolor = "grey", color = "blue", density = True)
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Плотность")
plt.title("Плотность распределения количества фармацевтов на 10000 населения по странам")
plt.xticks(intervals2, rotation = 45)
plt.legend(["Эмпирическая плотность"])
plt.show()

#третья гистограмма с плотностью распределения данных и кривой нормального распределения
sred_znach = 4.87
srednekvadrat_otlonenie = 4.3486
values3 = data.iloc[:,1]
intervals3 = [0.01, 3.1, 6.2, 9.3, 12.4, 15.5, 18.6, 21.7, 24.8]
plt.figure(figsize = (12,6))
plt.hist(values3, bins = intervals3, edgecolor = "grey", color = "blue", density = True)
x = np.linspace(0, 25, 1000)
norm_rasp = stats.norm.pdf(x, sred_znach, srednekvadrat_otlonenie)
plt.plot(x, norm_rasp, color = "orange")
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Плотность")
plt.title("Сравнение эмпирической плотности распределения с кривой нормального распределения")
plt.xticks(intervals3, rotation = 45)
plt.legend(["Эмпирическая плотность", "Кривая нормального распредления"])
plt.show()

#четвёртая гистограмма с новой выборкой
values4 = data.iloc[:,1]
intervals4 = [0.01, 3.1, 6.2, 9.3, 12.4, 15.5]
plt.figure(figsize = (12,6))
num4, intervals_array4, patches4 = plt.hist(values4, bins = intervals4, edgecolor = "grey", color = "blue")
plt.bar_label(patches4, padding = 3)
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Число стран")
plt.title("Распределение количества фармацевтов на 10000 населения по странам")
plt.xticks(intervals4, rotation = 45)
plt.legend(["Число стран с показателем количества фармацевтов из соответствующего интервала"])
plt.show()

#диаграмма boxplot
plt.figure(figsize = (12,6))
s.boxplot(y = data.iloc[:,1], showmeans = True, meanprops = {"marker":"x", "markeredgecolor":"black", "markersize":"8"})
plt.title("Диаграмма boxplot распределения количества фармацевтов на 10000 населения")
plt.ylabel("Численный показатель количества фармацевтов на 10000 населения")
plt.show()

#скрипичная диаграмма
plt.figure(figsize = (12,6))
s.violinplot(y = data.iloc[:,1])
plt.title("Скрипичная диаграмма распределения количества фармацевтов на 10000 населения")
plt.ylabel("Численный показатель количества фармацевтов на 10000 населения")
plt.show()