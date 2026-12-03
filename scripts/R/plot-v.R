library(ggplot2)
library(readr)

descriptors <- read_csv("data/toxin_descriptors.csv")
print(descriptors)

ggplot(descriptors, aes(x = name, y = logp, fill = name)) +
  geom_col() +
  scale_fill_brewer(palette = "Set2") +
  labs(title = "Lipophilicity (LogP) of each toxin",
       x = "Toxin",
       y = "LogP")
  theme(legend.position = "none")

ggsave("images/logp_barchart.png", width = 6, height = 4)