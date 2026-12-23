import numpy
import pandas
import plotly.express as px
import plotly.graph_objects as go
from IPython.display import display

# %% 01. Исходные данные
# Источник: Kaggle, Yasser H. — Titanic Dataset. Одна строка соответствует пассажиру. Изучим связь тарифа Fare с классом билета Pclass и портом посадки Embarked. Тариф указан в фунтах стерлингов. Несколько пассажиров могут иметь общий билет, поэтому Fare не всегда равен расходам одного человека.
raw = pandas.read_csv("Titanic-Dataset.csv")
print(f"Строк: {len(raw)} · Столбцов: {raw.shape[1]}")
display(raw.head())
display(pandas.DataFrame({"Тип": raw.dtypes.astype(str),
                      "Уникальных": raw.nunique(), "Пропусков": raw.isna().sum()}))

# %% 02. Описательная статистика
# PassengerId — идентификатор. Pclass обозначает класс, Survived — исход (1 означает спасение). Для них и текстовых полей покажем частоты. SibSp и Parch — число братьев, сестёр и супругов, а также родителей и детей на борту соответственно.
display(raw[["Age", "SibSp", "Parch", "Fare"]].describe().T.round(2))
categories = ["Pclass", "Survived", "Sex", "Embarked", "Cabin", "Ticket", "Name"]
display(raw[categories].astype("category").describe().T)

# %% 03. Пропуски и дубликаты
# Возраст заполняем медианой. Для порта и каюты используем моду. У Cabin несколько мод, берём первую по алфавиту. Каюта неизвестна в 687 строках из 891, поэтому заполненные значения не используем для выводов о размещении пассажиров.
df = raw.copy()
for col in ["Age", "Embarked", "Cabin"]:
    value = df[col].median() if col == "Age" else df[col].mode().iloc[0]
    print(f"{col}: заменено {df[col].isna().sum()}, значение — {value}")
    df[col] = df[col].fillna(value)
print("Полных дубликатов:", df.duplicated().sum())
df = df.drop_duplicates().copy()
display(pandas.DataFrame({"До": raw.isna().sum(), "После": df.isna().sum()}))
assert not df.isna().any().any() and not df.duplicated().any()

# %% 04. Размер семьи и корреляции
# FamilySize включает самого пассажира и его родственников на борту. Матрица показывает коэффициенты корреляции Пирсона. Связь размера семьи с SibSp и Parch частично объясняется самой формулой. Класс рассматриваем как категорию и не включаем в расчёт.
df["FamilySize"] = 1 + df["SibSp"] + df["Parch"]
metrics = ["Age", "Fare", "SibSp", "Parch", "FamilySize", "Survived"]
corr = df[metrics].corr()
display(corr.round(3))

# %% 05. Тарифы по классам
# В каждом классе среднее выше медианы. Особенно заметна разница в первом классе: несколько дорогих билетов повышают среднее. Медиана меньше зависит от крайних значений.
df["Класс"] = df["Pclass"].map({1: "I класс", 2: "II класс", 3: "III класс"})
df["Порт"] = df["Embarked"].map({"C": "Шербур", "Q": "Квинстаун", "S": "Саутгемптон"})
summary = df.groupby("Класс")["Fare"].agg(
    Записей="size", Среднее="mean", Медиана="median")
display(summary.round(2))

# %% 06. Сводная таблица
# Первая таблица показывает средний тариф в фунтах, вторая — число записей в каждой группе. Среднее для первого класса в Квинстауне рассчитано всего по двум пассажирам.
pivot = df.pivot_table(index="Класс", columns="Порт", values="Fare", aggfunc="mean")
counts = pandas.crosstab(df["Класс"], df["Порт"])
display(pivot.round(2))
display(counts)

# %% 07. Пять самых дорогих билетов первого класса
# Сначала отбираем записи первого класса. Для каждого номера билета берём максимальный зарегистрированный тариф и считаем пассажиров с этим номером. Повторяющиеся тарифы не суммируем.
first = df.loc[df["Pclass"] == 1]
top = first.groupby("Ticket").agg(
    Тариф=("Fare", "max"), Пассажиров=("PassengerId", "size")
).nlargest(5, "Тариф")
display(top.round(2))

# %% 08. Средний тариф по классу и порту
# Во всех трёх портах самый высокий средний тариф у первого класса. В Шербуре разница между первым и третьим классами составляет около 93,50 фунта.
colors = ["#086B70", "#CF572B", "#5368B2"]
def chart(fig, title, x, y):
    fig.update_layout(template="plotly_white", title=dict(text=title, x=0.03),
                      xaxis_title=x, yaxis_title=y, height=490,
                      font=dict(family="Arial", color="#163447", size=14),
                      colorway=colors, margin=dict(t=95, b=70, r=35, l=80),
                      legend=dict(orientation="h", y=1.02, yanchor="bottom", title_text=""))
    fig.update_yaxes(gridcolor="#E2EBEF")
    fig.show()

bars = go.Figure()
for port in pivot.columns:
    bars.add_bar(x=pivot.index, y=pivot[port], name=port,
                 texttemplate="%{y:.2f}", textposition="outside", cliponaxis=False,
                 hovertemplate="%{x}: £%{y:.2f}<extra>%{fullData.name}</extra>")
bars.update_layout(barmode="group", yaxis_range=[0, pivot.max().max() * 1.18])
chart(bars, "Средний тариф по портам посадки", "Класс билета", "Средний тариф, £")

# %% 09. Распределение тарифов
# Линия внутри прямоугольника показывает медиану, границы — первый и третий квартили. Отдельные точки за усами обозначают выбросы. У первого класса самый широкий межквартильный размах.
box = px.box(df.sort_values("Класс"), x="Класс", y="Fare", color="Класс",
             points="outliers", color_discrete_sequence=colors)
box.update_layout(showlegend=False)
chart(box, "Распределение тарифов по классам", "Класс билета", "Тариф, £")

# %% 10. Возраст и тариф
# Дат наблюдений нет. Чтобы замена пропусков медианой не создавала скопление точек на отметке 28 лет, для этого графика и линии тренда используем только исходно известный возраст. Линию строим методом наименьших квадратов.
known = df.loc[raw["Age"].notna()].sort_values("Класс")
scatter = px.scatter(known, x="Age", y="Fare", color="Класс", opacity=0.56,
                     labels={"Age": "Возраст", "Fare": "Тариф, £"},
                     color_discrete_sequence=colors)
slope, intercept = numpy.polyfit(known["Age"], known["Fare"], 1)
ends = numpy.array([known["Age"].min(), known["Age"].max()])
scatter.add_scatter(x=ends, y=slope * ends + intercept, mode="lines",
                    name="Общий тренд", line=dict(color="#172D42", width=3))
print(f"Наблюдений: {len(known)} · r = {known['Age'].corr(known['Fare']):.3f}")
chart(scatter, "Связь возраста с тарифом", "Возраст, лет", "Тариф, £")

# %% 11. Тепловая карта
# Цвет и подпись показывают средний тариф. При наведении виден размер группы.
heat = go.Figure(go.Heatmap(
    x=pivot.columns, y=pivot.index, z=pivot.to_numpy(), customdata=counts.to_numpy(),
    colorscale=["#E5F5EF", "#65C1B5", "#045461"], colorbar_title="£",
    xgap=3, ygap=3, texttemplate="£%{z:.2f}",
    hovertemplate="%{y} · %{x}<br>Среднее: £%{z:.2f}<br>Записей: %{customdata}<extra></extra>"))
heat.update_yaxes(autorange="reversed")
chart(heat, "Средний тариф по классу и порту", "Порт посадки", "Класс билета")

# %% Выводы
# Медианный тариф первого класса (£60,29) примерно в 7,5 раза выше медианы третьего (£8,05). Наибольшее среднее в сводной таблице — £104,72 у пассажиров первого класса из Шербура. Линейная связь возраста с тарифом слабая: по одному возрасту трудно оценить стоимость билета.
