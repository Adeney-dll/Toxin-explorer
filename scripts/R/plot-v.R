library(ggplot2)
library(readr)
library(tidyr)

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

ggplot(descriptors, aes(x = name, y = mol_weight, fill = name)) +
  geom_col() +
  scale_fill_brewer(palette = "Set2") +
  labs(title = "Molecular weight of each toxin",
       x = "Toxin",
       y = "Molecular weight (g/mol)") +
  theme(legend.position = "none")

ggsave("images/molweight_barchart.png", width = 6, height = 4)


similarity <- read_csv("data/similarity_matrix.csv")
colnames(similarity)[1] <- "toxin_a"
print(similarity)

similarity_long <- pivot_longer(similarity,
                                cols = -toxin_a,
                                names_to = "toxin_b",
                                values_to = "score")
print(similarity_long)

ggplot(similarity_long, aes(x = toxin_a, y = toxin_b, fill = score)) +
  geom_tile() +
  geom_text(aes(label = score)) +
  scale_fill_gradient(low = "white", high = "steelblue", limits = c(0, 1)) +
  labs(title = "Structural similarity between toxins (Tanimoto)",
       x = "",
       y = "",
       fill = "Similarity")

ggsave("images/similarity_heatmap.png", width = 7, height = 5)