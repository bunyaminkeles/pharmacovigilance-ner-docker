from transformers import AutoTokenizer, AutoModelForTokenClassification

model_name = "d4data/biomedical-ner-all"
save_directory = "./models/pv_model" # Modeli buraya indireceğiz

print(f"Model indiriliyor: {model_name}...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForTokenClassification.from_pretrained(model_name)

# Kaydet
tokenizer.save_pretrained(save_directory)
model.save_pretrained(save_directory)
print(f"Model başarıyla şuraya kaydedildi: {save_directory}")