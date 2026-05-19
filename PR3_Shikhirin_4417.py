import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from factor_analyzer import FactorAnalyzer
from factor_analyzer.factor_analyzer import calculate_bartlett_sphericity, calculate_kmo
from scipy import stats
import statsmodels.api as sm

# ==========================================
# 1. Импорт данных
# ==========================================
#researching_file_origin = "D:\pr3.xlsx" #исходная матрица
#origin = pd.read_excel(researching_file_origin)
#print(origin)
researching_file = "D:\pr3new.xlsx" #инвертированная матрица
data = pd.read_excel(researching_file)
#print(data)

# ==========================================
# 2. Представление данных
# ==========================================
#средние значения
question_columns = data.columns[5:]
question_means = data[question_columns].mean()
plt.figure(figsize=(16,10))
bars = plt.bar(question_columns, question_means, edgecolor = "grey", color = "blue")
plt.bar_label(bars, padding=3)
plt.xlabel("Номера вопросов")
plt.ylabel("Средние значения ответов от всех респондентов")
plt.xticks(question_columns, rotation=45)
plt.title("Показатели средних значений всех ответов на каждый из вопросов")
plt.legend(["Среднее значение ответа на определённый вопрос"])
#lt.show()
#среднеквадратическое отклонение
question_std = data[question_columns].std(ddof=0)
plt.figure(figsize=(16,10))
bars = plt.bar(question_columns, question_std, edgecolor = "grey", color = "blue")
plt.bar_label(bars, padding=3)
plt.xlabel("Номера вопросов")
plt.ylabel("Среднеквадратическое отклонения ответов от всех респондентов")
plt.xticks(question_columns, rotation=45)
plt.title("Показатели среднеквадратического отклонения всех ответов на каждый из вопросов")
plt.legend(["Среднеквадратическое отклонение ответа на определённый вопрос"])
plt.show()

# ==========================================
# 3. Метод факторного анализа объектов 
# ==========================================
print("Критерий сферичности Бартлетта + Критерий КМО")
blocks = {
    "Поведенческие риски": data[question_columns[0:5]],
    "Медицинская грамотность": data[question_columns[5:10]],
    "Здоровый образ жизни": data[question_columns[10:15]]
    }
n_factors1 = 1
for name, block in blocks.items():
    print(name)
    bartlett_value1, p_value1 = calculate_bartlett_sphericity(block)
    print(f"Значение статистики критерия сферичности Бартлетта = {bartlett_value1}, значение p-value = {p_value1}")
    kmo_array1, kmo_total1 = calculate_kmo(block)
    print(f"Общее статистики критерия КМО = {kmo_total1}")
    print('='*100)
    factors1 = FactorAnalyzer(n_factors=n_factors1, rotation=None)
    factors1.fit(block)
    loadings1 = pd.DataFrame(factors1.loadings_, columns = [f"Фактор — {name}"], index=block.columns)
    print("        Матрица факторных нагрузок")
    print(loadings1.round(3))
    print('='*100)

# ==========================================
# 4. Метод факторного анализа респондентов
# ==========================================
data["Индекс поведенческих рисков"] = data[question_columns[0:5]].mean(axis=1)
data["Индекс мед. грамотности"] = data[question_columns[5:10]].mean(axis=1)
data["Индекс ЗОЖ"] = data[question_columns[10:15]].mean(axis=1)
respondents_matrix = data[["Индекс поведенческих рисков", "Индекс мед. грамотности", "Индекс ЗОЖ"]]
bartlett_value2, p_value2 = calculate_bartlett_sphericity(respondents_matrix)
print(f"Значение статистики критерия сферичности Бартлетта = {bartlett_value2}, значение p-value = {p_value2}")
kmo_array2, kmo_total2 = calculate_kmo(respondents_matrix)
print(f"Общее статистики критерия КМО = {kmo_total2}")
print('='*100)
factors2 = FactorAnalyzer(rotation=None)
factors2.fit(respondents_matrix)
eigenvalues, _ = factors2.get_eigenvalues()
n_values2 = sum(eigenvalues > 1)
if n_values2 < 1:
    n_values2 = 1
print(f"Количество определённых для модели факторного анализа респондентов факторов = {n_values2}")
print("="*50)
factors2 = FactorAnalyzer(n_factors=n_values2, rotation="varimax")
factors2.fit(respondents_matrix)
loadings2 = pd.DataFrame(factors2.loadings_, columns=[f"Фактор {i+1}" for i in range(n_values2)], index=respondents_matrix.columns)
print("Матрица факторных нагрузок с методом вращения Varimax")
print(loadings2.round(3))
print("="*50)

# ==========================================
# 5. Оценка согласованности
# ==========================================
print("Использование критерия Фридмана")
friedman_data = []
for column in question_columns:
    friedman_data.append(data[column])
friedman_value, pvalue = stats.friedmanchisquare(*friedman_data)
a = 0.05
proverka_friedman = pvalue > a 
if proverka_friedman:
    print(f"При значении статистики критерия = {friedman_value} и pvalue = {pvalue} нулевая гипотеза принимается")
else:
    print(f"При значении статистики критерия = {friedman_value} и pvalue = {pvalue} принимается альтернативная гипотеза. Нулевая гипотеза отвергается")
print("="*50)
print("Расчёт коэффициента конкордации Кендалла")
rank_matrix = data[question_columns].rank(axis=1, method="average")
d = rank_matrix.shape[0]
m = rank_matrix.shape[1]
r_sred = ((m + 1) * d) / 2
S = np.sum((rank_matrix.sum() - r_sred) ** 2)
Ts_total = 0
for s in range(d):
    row = rank_matrix.iloc[s]
    nums = row.value_counts()
    Ts = 0
    for h in nums:
        Ts += h**3 - h
    Ts_total += Ts
W = (12 * S) / (d**2 * (m**3 - m) - d * Ts_total)
print(f"Значение коэффициента конкордации Кендалла W = {W}")

# ==========================================
# 6. Регрессионный анализ
# ==========================================
data["Пол_шкала"] = data["Пол"].map({"Мужской": 1, "Женский": 0})
data["Группа_шкала"] = data["Группа"].map({4414: 1, 4415: 2, 4416: 3, 4417: 4, "Другое": 5})
Y_regr = data["Вопрос №9"]
X_regr = data[["Пол_шкала", "Группа_шкала", "Профильный вопрос №1", "Профильный вопрос №2"]]
X_regr = sm.add_constant(X_regr)
model_regr = sm.OLS(Y_regr, X_regr)
results_regr = model_regr.fit() 
print(results_regr.summary())

# ==========================================
# 7. Перерасчёт оценки согласованности
# ==========================================
risk_indexes = data[question_columns[0:5]].mean(axis=1)
med_indexes = data[question_columns[5:10]].mean(axis=1)
zozh_indexes = data[question_columns[10:15]].mean(axis=1)
all_indexes = pd.DataFrame({"Индексы поведенческих рисков": risk_indexes, 
                            "Индексы медицинской грамотности": med_indexes, 
                            "Индексы здорового образа жизни": zozh_indexes})
respondent_indexes_srznach = all_indexes.mean(axis=1)
total_indexes_srznach = respondent_indexes_srznach.mean()
otklonenia = abs(respondent_indexes_srznach - total_indexes_srznach)
bad_respondents = otklonenia.nlargest(3).index
print(f"Плохими респондентами признавались респонденты со следующим порядковым номером: {[i+1 for i in bad_respondents]}")
matrix_new = data[question_columns].drop(index=bad_respondents)
print("Перерасчёт критерия Фридмана")
friedman_new_data = []
for column in question_columns:
    friedman_new_data.append(matrix_new[column])
new_friedman_value, new_pvalue = stats.friedmanchisquare(*friedman_new_data)
new_proverka_friedman = new_pvalue > a 
if new_proverka_friedman:
    print(f"При перерасчитанном значении статистики критерия = {new_friedman_value} и pvalue = {new_pvalue} нулевая гипотеза принимается")
else:
    print(f"При перерассчитанном значении статистики критерия = {new_friedman_value} и pvalue = {new_pvalue} принимается альтернативная гипотеза. Нулевая гипотеза отвергается")
print("="*50)
print("Перерасчёт коэффициента конкордации Кендалла")
new_rank_matrix = matrix_new[question_columns].rank(axis=1, method="average")
d_new = new_rank_matrix.shape[0]
m_new = new_rank_matrix.shape[1]
r_sred_new = ((m_new + 1) * d_new) / 2
S_new = np.sum((new_rank_matrix.sum() - r_sred_new) ** 2)
Ts_total_new = 0
for s in range(d_new):
    row = new_rank_matrix.iloc[s]
    nums = row.value_counts()
    Ts = 0
    for h in nums:
        Ts += h**3 - h
    Ts_total_new += Ts
W_new = (12 * S_new) / (d_new**2 * (m_new**3 - m_new) - d_new * Ts_total_new)
print(f"Перерасчитанное значение коэффициента конкордации Кендалла W = {W_new}")