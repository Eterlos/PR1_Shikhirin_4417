from matplotlib import use
import pandas as p
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

#импортирование данных
researching_file1 = "D:\data1.xlsx"
data1 = p.read_excel(researching_file1, skiprows = 1) #удаление ненужной первой заголовочной строки таблицы
data1 = data1.drop(data1.columns[1], axis = 1) #удаление ненужного столбца с годом
data1 = data1.iloc[:-2] #удаление ненужных последних строк таблицы
values1 = data1.iloc[:,1]
print(data1)
print('-'*100)
researching_file2 = "D:\data2.xlsx"
data2 = p.read_excel(researching_file2, skiprows = 1) 
data2 = data2.drop(data2.columns[1], axis = 1) 
data2 = data2.iloc[:-2] 
print(data2)
print('-'*100)
researching_file3 = "D:\data3.xlsx"
data3 = p.read_excel(researching_file3, skiprows = 1) 
data3 = data3.drop(data3.columns[1], axis = 1) 
data3 = data3.iloc[:-2] 
print(data3)

#гистограмма с распределением данных первой дополнительной выборки
values2 = data2.iloc[:,1]
min_value = min(values2)
max_value = max(values2)
n = len(values2)
k = round(1 + 3.3 * np.log10(n))
intervals2 = np.linspace(min_value, max_value, k)
plt.figure(figsize = (12,6))
num_2, intervals_array_2, patches_2 = plt.hist(values2, bins = intervals2, edgecolor = "grey", color = "blue")
plt.bar_label(patches_2, padding = 3)
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Число стран, шт")
plt.title("Распределение количества врачей на 10000 населения по странам за 2019 год")
plt.xticks(intervals2, rotation = 45)
plt.legend(["Число стран с показателем количества врачей из соответствующего интервала"])
plt.show()

print('-'*100)
print("Использование критерия Андерсона-Дарлинга для проверки нормальности")
crit1 = stats.anderson(values2, "norm")
print(f"Значение статистики: {crit1.statistic}")
print(f"Уровни значимости: {crit1.significance_level}")
print(f"Критические значения: {crit1.critical_values}")

print('-'*100)
print("Использование критерия корреляции Спирмана")
crit2 = stats.spearmanr(values1, values2, axis=0, nan_policy='propagate', alternative='two-sided')
print(f"Значение статистики: {crit2.statistic}")
print(f"p-значение: {crit2.pvalue}")

print('-'*100)
print("Использование критерия корреляции Кендалла")
crit3 = stats.kendalltau(values1, values2, nan_policy='propagate',  method='auto', variant='b', alternative='two-sided')
print(f"Значение статистики: {crit3.statistic}")
print(f"p-значение: {crit3.pvalue}")

print('-'*100)
print("Использование критерия Манна-Уитни")
crit4 = stats.mannwhitneyu(values1, values2, use_continuity=True, alternative='two-sided', method='auto', nan_policy='propagate', keepdims=False)
print(f"Значение статистики: {crit4.statistic}")
print(f"p-значение: {crit4.pvalue}")

print('-'*100)
print("Использование медианного критерия")
crit5 = stats.median_test(values1, values2, ties='below', correction=True, lambda_=1, nan_policy='propagate')
print(f"Значение статистики: {crit5.statistic}")
print(f"p-значение: {crit5.pvalue}")
print(f"Общая медиана выборок: {crit5.median}")

#гистограмма с плотностью распределения данных и кривой нормального распределения для первой дополнительной выборки
sred_znach2 = values2.mean()
srednekvadrat_otlonenie2 = values2.std()
plt.figure(figsize = (12,6))
plt.hist(values2, bins = intervals2, edgecolor = "grey", color = "blue", density = True)
x2 = np.linspace(0, 87, 1000)
norm_rasp2 = stats.norm.pdf(x2, sred_znach2, srednekvadrat_otlonenie2)
plt.plot(x2, norm_rasp2, color = "orange")
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Плотность")
plt.title("Сравнение эмпирической плотности распределения с кривой нормального распределения для выборки с врачами")
plt.xticks(intervals2, rotation = 45)
plt.legend(["Эмпирическая плотность", "Кривая нормального распредления"])
plt.show()

print('-'*100)
print("Использование критерия Вилкоксона")
crit6 = stats.wilcoxon(values1, values2, zero_method='wilcox', correction=False, alternative='two-sided', method='auto', nan_policy='propagate', keepdims=False)
print(f"Значение статистики: {crit6.statistic}")
print(f"p-значение: {crit6.pvalue}")

#гистограмма с распределением данных второй дополнительной выборки
values3 = data3.iloc[:,1]
min_value = min(values3)
max_value = max(values3)
n = len(values3)
k = round(1 + 3.3 * np.log10(n))
intervals3 = np.linspace(min_value, max_value, k)
plt.figure(figsize = (12,6))
num_3, intervals_array_3, patches_3 = plt.hist(values3, bins = intervals3, edgecolor = "grey", color = "blue")
plt.bar_label(patches_3, padding = 3)
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Число стран, шт")
plt.title("Распределение количества стоматологов на 10000 населения по странам за 2019 год")
plt.xticks(intervals3, rotation = 45)
plt.legend(["Число стран с показателем количества стоматологов из соответствующего интервала"])
plt.show()

print('-'*100)
print("Использование критерия д'Агостино")
crit7 = stats.normaltest(values3)
print(f"Значение статистики: {crit7.statistic}")
print(f"p-значение: {crit7.pvalue}")

#гистограмма с плотностью распределения данных и кривой нормального распределения для второй дополнительной выборки
sred_znach3 = values3.mean()
srednekvadrat_otlonenie3 = values3.std()
plt.figure(figsize = (12,6))
plt.hist(values3, bins = intervals3, edgecolor = "grey", color = "blue", density = True)
x3 = np.linspace(0, 18, 1000)
norm_rasp3 = stats.norm.pdf(x3, sred_znach3, srednekvadrat_otlonenie3)
plt.plot(x3, norm_rasp3, color = "orange")
plt.xlabel("Интервалы значений показателей")
plt.ylabel("Плотность")
plt.title("Сравнение эмпирической плотности распределения с кривой нормального распределения для выборки со стоматологами")
plt.xticks(intervals3, rotation = 45)
plt.legend(["Эмпирическая плотность", "Кривая нормального распредления"])
plt.show()

print('-'*100)
print("Использование критерия Фридмана")
crit8 = stats.friedmanchisquare(values1, values2, values3)
print(f"Значение статистики: {crit8.statistic}")
print(f"p-значение: {crit8.pvalue}")