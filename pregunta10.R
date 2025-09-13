install.packages("dplyr")
library(ggplot2)
library(dplyr)

datos <- read.csv("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/CSV/problemas_del_corazon-5.csv")

conteo_cardiaco <- datos %>%
  mutate(cardiaco = factor(cardiaco, labels = c("No", "Sí"))) %>%
  count(cardiaco) %>%
  mutate(
    porcentaje = n / sum(n) * 100,
    etiqueta_pos = cumsum(porcentaje) - 0.5 * porcentaje
  )

ggplot(conteo_cardiaco, aes(x = "", y = porcentaje, fill = cardiaco)) +
  geom_col(width = 1) +
  coord_polar(theta = "y") +
  geom_text(aes(y = etiqueta_pos, label = paste0(round(porcentaje, 1), "%")),
            color = "white", size = 5) +
  labs(
    title = "Diagrama de Sectores de la Variable CARDIACO",
    fill = "Presenta Problema Cardiaco",
    x = NULL,
    y = NULL
  ) +
  theme_void()
