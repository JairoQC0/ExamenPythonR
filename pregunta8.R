library(ggplot2)

datos <- read.csv("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/CSV/problemas_del_corazon-5.csv")

head(datos)


ggplot(datos, aes(x = presion)) +
  geom_histogram(binwidth = 5, color = "black", fill = "skyblue") +
  labs(title = "Histograma de la variable presion",
       x = "Presión",
       y = "Frecuencia") +
  theme_minimal()
