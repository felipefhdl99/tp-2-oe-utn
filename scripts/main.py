import requests
import pandas as pd
import io

def load_data() -> pd.DataFrame:
  dataset_url = 'https://datahub.io/core/global-temp/_r/-/data/monthly.csv'
  # Buscamos la informacion
  response = requests.get(url = dataset_url)
  # Generamos el dataframe a partir del contenido de la respuesta
  # Como la respuesta son bytes usamos io para que lo trate como un csv apto para pandas
  df = pd.read_csv(io.BytesIO(response.content))
  # Guardamos el archivos
  df.to_csv('./datos/datasets.csv')
  return df

def process_data(df: pd.DataFrame):
  # Agrupamos por año calculando la temperatura promedio, el minimo y maximo para cada año
  df["Year"] = pd.to_datetime(df['Year'], format='%Y-%m')
  df = df.groupby('Year').agg(promedio=('Mean', 'mean'), maxima=('Mean', 'max'), minima=('Mean', 'min')).reset_index()
  df['Decada'] = (df['Year'].dt.year // 10) * 10
  return df

def create_plot(df: pd.DataFrame):
  df = df.copy()
  df = df.groupby('Decada').agg(promedio=('promedio', 'mean'), maxima=('maxima', 'max'), minima=('minima', 'min'))
  ax = df.plot(y=['promedio', 'maxima', 'minima'], kind='line', style='o-')
  fig = ax.get_figure()
  fig.savefig('./resultados/grafico_resultados.png')


if __name__ == "__main__":
  df = load_data()
  df = process_data(df)
  df.to_csv('./resultados/resultados.csv')
  create_plot(df)
