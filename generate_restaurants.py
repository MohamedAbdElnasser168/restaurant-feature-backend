import csv
import os
import random

# Governorate capitals coordinates and mock areas
GOVERNORATES = {
    "Cairo": {
        "lat": 30.0444, "lng": 31.2358,
        "areas": ["Zamalek", "Maadi", "Nasr City", "Heliopolis", "New Cairo", "Garden City", "Downtown", "Sheraton"],
        "name_ar": "القاهرة"
    },
    "Giza": {
        "lat": 29.9870, "lng": 31.2118,
        "areas": ["Mohandessin", "Dokki", "Haram", "Faisal", "6th of October", "Sheikh Zayed", "Agouza"],
        "name_ar": "الجيزة"
    },
    "Alexandria": {
        "lat": 31.2001, "lng": 29.9187,
        "areas": ["Smouha", "Roushdy", "Sidi Gaber", "Stanley", "Mandara", "Gleem", "San Stefano", "Miami"],
        "name_ar": "الإسكندرية"
    },
    "Qalyubia": {
        "lat": 30.4621, "lng": 31.1824,
        "areas": ["Benha", "Qalyoub", "El Obour", "Shubra El Kheima", "Khanka", "Shebin El Qanater"],
        "name_ar": "القليوبية"
    },
    "Gharbia": {
        "lat": 30.7865, "lng": 31.0004,
        "areas": ["Tanta", "Kafr El Zayat", "El Mahalla El Kubra", "Zifta", "Samanoud"],
        "name_ar": "الغربية"
    },
    "Monufia": {
        "lat": 30.5576, "lng": 31.0075,
        "areas": ["Shibin El Kom", "Menouf", "Ashmoun", "Sadat City", "Quesna", "Tala"],
        "name_ar": "المنوفية"
    },
    "Sharqia": {
        "lat": 30.5843, "lng": 31.5036,
        "areas": ["Zagazig", "Bilbeis", "10th of Ramadan", "Abu Hammad", "Minya El Qamh", "Faqous"],
        "name_ar": "الشرقية"
    },
    "Dakahlia": {
        "lat": 31.0417, "lng": 31.3785,
        "areas": ["Mansoura", "Talkha", "Mit Ghamr", "Dekernes", "Senbellawein", "El Manzalah"],
        "name_ar": "الدقهلية"
    },
    "Damietta": {
        "lat": 31.4175, "lng": 31.8144,
        "areas": ["Damietta City", "Ras El Bar", "New Damietta", "Kafr Saad", "Faraskour"],
        "name_ar": "دمياط"
    },
    "Kafr El Sheikh": {
        "lat": 31.1111, "lng": 30.9388,
        "areas": ["Kafr El Sheikh City", "Desouk", "Metoubes", "Fuwwah", "Baltim", "Qallin"],
        "name_ar": "كفر الشيخ"
    },
    "Beheira": {
        "lat": 31.0381, "lng": 30.4688,
        "areas": ["Damanhur", "Kafr El Dawar", "Kom Hamada", "Abu Hummus", "Rashid", "Itay El Barud"],
        "name_ar": "البحيرة"
    },
    "Ismailia": {
        "lat": 30.5965, "lng": 32.2715,
        "areas": ["Ismailia City", "Fayed", "El Qantara", "El Tell El Kebir", "Abu Suweir"],
        "name_ar": "الإسماعيلية"
    },
    "Port Said": {
        "lat": 31.2625, "lng": 32.3061,
        "areas": ["El Tarh El Bahr", "El Arab", "El Manakh", "Port Fouad", "Al Zohour"],
        "name_ar": "بورسعيد"
    },
    "Suez": {
        "lat": 29.9667, "lng": 32.5333,
        "areas": ["Port Tawfik", "El Arbaeen", "Faisal", "Attaka", "Ganayen"],
        "name_ar": "السويس"
    },
    "Faiyum": {
        "lat": 29.3084, "lng": 30.8428,
        "areas": ["Fayoum City", "Sinnuris", "Tunis Village", "Ibshaway", "Itsa", "Tamiya"],
        "name_ar": "الفيوم"
    },
    "Beni Suef": {
        "lat": 29.0731, "lng": 31.0974,
        "areas": ["Beni Suef City", "Nasser", "Biba", "Ahnasia", "El Wasty", "Sumusta"],
        "name_ar": "بني سويف"
    },
    "Minya": {
        "lat": 28.0833, "lng": 30.7500,
        "areas": ["Minya City", "Mallawi", "Samalut", "Abu Qurqas", "Bani Mazar", "Maghagha"],
        "name_ar": "المنيا"
    },
    "Assiut": {
        "lat": 27.1800, "lng": 31.1837,
        "areas": ["Asyut City", "Dairut", "Abnoub", "Manfalut", "Abu Tig", "El Badari"],
        "name_ar": "أسيوط"
    },
    "Sohag": {
        "lat": 26.5591, "lng": 31.6957,
        "areas": ["Sohag City", "Akhmim", "Tahta", "Jirja", "Balyana", "Maragha"],
        "name_ar": "سوهاج"
    },
    "Qena": {
        "lat": 26.1648, "lng": 32.7265,
        "areas": ["Qena City", "Nag Hammadi", "Qus", "Deshna", "Abu Tesht", "Farshut"],
        "name_ar": "قنا"
    },
    "Luxor": {
        "lat": 25.6872, "lng": 32.6396,
        "areas": ["East Bank", "West Bank", "Karnak", "Armant", "Esna", "El Tod"],
        "name_ar": "الأقصر"
    },
    "Aswan": {
        "lat": 24.0889, "lng": 32.8998,
        "areas": ["Aswan City", "Kom Ombo", "Philae", "Edfu", "Abu Simbel", "Daraw"],
        "name_ar": "أسوان"
    },
    "Red Sea": {
        "lat": 27.2579, "lng": 33.8116,
        "areas": ["Hurghada", "El Gouna", "Sahl Hasheesh", "Safaga", "Marsa Alam", "Quseir"],
        "name_ar": "البحر الأحمر"
    },
    "New Valley": {
        "lat": 25.4412, "lng": 30.5475,
        "areas": ["Kharga Oasis", "Dakhla Oasis", "Farafra Oasis", "Mut", "Baris", "Balat"],
        "name_ar": "الوادي الجديد"
    },
    "Matrouh": {
        "lat": 31.3543, "lng": 27.2373,
        "areas": ["Marsa Matrouh City", "Siwa Oasis", "El Alamein", "Dabaa", "Sidi Barrani"],
        "name_ar": "مطروح"
    },
    "North Sinai": {
        "lat": 31.1306, "lng": 33.7997,
        "areas": ["Arish City", "Bir El Abd", "Rafah", "Sheikh Zuweid", "Nekhel"],
        "name_ar": "شمال سيناء"
    },
    "South Sinai": {
        "lat": 28.2412, "lng": 33.6231,
        "areas": ["Sharm El Sheikh", "Dahab", "El Tor City", "Nuweiba", "Saint Catherine", "Taba"],
        "name_ar": "جنوب سيناء"
    }
}

RESTAURANT_TEMPLATES = [
    {
        "name_prefix": "Fit Kitchen", "name_ar_prefix": "فيت كيتشن",
        "category": "Healthy Meals", "cuisine_type": "Diet Meals & Calculated Calories"
    },
    {
        "name_prefix": "Glow Healthy", "name_ar_prefix": "جلو هيلثي",
        "category": "Healthy Bowls & Wraps", "cuisine_type": "Salads & Bowls & Wraps"
    },
    {
        "name_prefix": "Clean Eatz", "name_ar_prefix": "كلين إيتس",
        "category": "Healthy Fast Food", "cuisine_type": "Healthy Burgers & Sandwiches"
    },
    {
        "name_prefix": "Zero Calorie", "name_ar_prefix": "زيرو كالوري",
        "category": "Diet Restaurant", "cuisine_type": "Grilled & Diet Calculated Meals"
    },
    {
        "name_prefix": "Ocean Fresh Grills", "name_ar_prefix": "أوشن فريش جريلز",
        "category": "Seafood", "cuisine_type": "Fresh Grilled Seafood"
    },
    {
        "name_prefix": "Pure & Green", "name_ar_prefix": "بيور آند جرين",
        "category": "Vegan Healthy", "cuisine_type": "Plant-Based Bowls & Smoothies"
    },
    {
        "name_prefix": "The Salad Bar", "name_ar_prefix": "ذا سالاد بار",
        "category": "Salads & Healthy", "cuisine_type": "Salads & Soups & Grills"
    },
    {
        "name_prefix": "Diet House", "name_ar_prefix": "دايت هاوس",
        "category": "Healthy Fast Food", "cuisine_type": "Healthy Burgers & Sandwiches"
    },
    {
        "name_prefix": "Healthy Grills", "name_ar_prefix": "هيلثي جريلز",
        "category": "Grilled Healthy", "cuisine_type": "Egyptian Grills & Salads"
    },
    {
        "name_prefix": "Lychee Express", "name_ar_prefix": "ليتشي إكسبريس",
        "category": "Healthy Juices & Bowls", "cuisine_type": "Smoothies & Salads"
    }
]

def load_existing_restaurants(csv_path):
    restaurants = []
    if os.path.exists(csv_path):
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                restaurants.append(row)
    return restaurants

def generate_data():
    csv_path = os.path.join(os.path.dirname(__file__), "healthy_restaurants_egypt.csv")
    existing_restaurants = load_existing_restaurants(csv_path)
    
    print(f"Loaded {len(existing_restaurants)} existing restaurants.")
    
    target_total = 300
    needed = target_total - len(existing_restaurants)
    
    if needed <= 0:
        print("Dataset already contains 300 or more records.")
        return
        
    print(f"Generating {needed} new healthy restaurants...")
    
    gov_list = list(GOVERNORATES.keys())
    
    # We want to distribute the generation across ALL governorates.
    # First, let's explicitly inject a set of high-quality test restaurants in Benha (Qalyubia).
    benha_tests = [
        {
            "name": "Benha Diet House", "name_ar": "دايت هاوس بنها",
            "city": "Qalyubia", "area": "Benha", "address": "El-Villah Street, Benha",
            "latitude": "30.4682", "longitude": "31.1855",
            "category": "Healthy Fast Food", "cuisine_type": "Healthy Burgers & Sandwiches",
            "healthy_score": "9", "price_range": "$$", "phone": "01012345678", "website": "www.diethousebenha.com"
        },
        {
            "name": "Lychee Benha", "name_ar": "ليتشي بنها",
            "city": "Qalyubia", "area": "Benha", "address": "Al-Ahram Street, Benha",
            "latitude": "30.4625", "longitude": "31.1890",
            "category": "Healthy Juices & Bowls", "cuisine_type": "Smoothies & Salads",
            "healthy_score": "9", "price_range": "$$", "phone": "01187654321", "website": "www.lycheebenha.com"
        },
        {
            "name": "Fit Kitchen Benha", "name_ar": "فيت كيتشن بنها",
            "city": "Qalyubia", "area": "Benha", "address": "El-Corniche Street, Benha",
            "latitude": "30.4655", "longitude": "31.1812",
            "category": "Healthy Meals", "cuisine_type": "Diet Meals & Calculated Calories",
            "healthy_score": "10", "price_range": "$$$", "phone": "01234567890", "website": "www.fitkitchenbenha.com"
        },
        {
            "name": "Benha Seafood House", "name_ar": "بيت مأكولات البحرية بنها",
            "city": "Qalyubia", "area": "Benha", "address": "Saad Zaghloul Street, Benha",
            "latitude": "30.4590", "longitude": "31.1870",
            "category": "Seafood", "cuisine_type": "Fresh Grilled Seafood",
            "healthy_score": "8", "price_range": "$$$", "phone": "01598765432", "website": "www.benhaseafood.com"
        },
        {
            "name": "Benha Healthy Grills", "name_ar": "مشويات بنها الصحية",
            "city": "Qalyubia", "area": "Benha", "address": "Atrib, Benha",
            "latitude": "30.4605", "longitude": "31.1920",
            "category": "Grilled Healthy", "cuisine_type": "Egyptian Grills & Salads",
            "healthy_score": "9", "price_range": "$$", "phone": "01099887766", "website": "www.healthygrillsbenha.com"
        },
        {
            "name": "Zero Calorie Benha", "name_ar": "زيرو كالوري بنها",
            "city": "Qalyubia", "area": "Benha", "address": "Farid Nada Street, Benha",
            "latitude": "30.4670", "longitude": "31.1838",
            "category": "Diet Restaurant", "cuisine_type": "Grilled & Diet Calculated Meals",
            "healthy_score": "9", "price_range": "$$", "phone": "01122334455", "website": "www.zerocaloriebenha.com"
        }
    ]

    new_restaurants = []
    current_id = len(existing_restaurants) + 1

    # Add Benha test cases
    for item in benha_tests:
        item["id"] = str(current_id)
        new_restaurants.append(item)
        current_id += 1

    # We will pick a governorate for each remaining needed restaurant round-robin.
    remaining_needed = needed - len(benha_tests)
    for i in range(remaining_needed):
        gov_name = gov_list[i % len(gov_list)]
        gov_info = GOVERNORATES[gov_name]
        
        # Choose a template
        template = random.choice(RESTAURANT_TEMPLATES)
        
        # Generate names
        rand_suffix = f" {random.randint(2, 99)}" if i >= len(gov_list) else ""
        name = f"{template['name_prefix']}{rand_suffix}"
        name_ar = f"{template['name_ar_prefix']}{rand_suffix}"
        
        # Area selection
        area = random.choice(gov_info["areas"])
        address = f"{area} Main Street, {gov_name}"
        
        # Coordinates (slightly offset from the capital coordinates)
        # 1 degree lat is ~111km. Offset of 0.015 is ~1.6km.
        lat_offset = random.uniform(-0.015, 0.015)
        lng_offset = random.uniform(-0.015, 0.015)
        latitude = round(gov_info["lat"] + lat_offset, 4)
        longitude = round(gov_info["lng"] + lng_offset, 4)
        
        healthy_score = random.randint(7, 10)
        price_range = random.choice(["$", "$$", "$$$"])
        
        # Mock phone number
        phone_prefix = random.choice(["010", "011", "012", "015"])
        phone = f"{phone_prefix}{random.randint(10000000, 99999999)}"
        
        # Mock website
        clean_name = template['name_prefix'].lower().replace(" ", "").replace("&", "")
        website = f"www.{clean_name}{rand_suffix.strip()}.com"
        
        row = {
            "id": str(current_id),
            "name": name,
            "name_ar": name_ar,
            "city": gov_name, # Use Governorate name for city
            "area": area,
            "address": address,
            "latitude": str(latitude),
            "longitude": str(longitude),
            "category": template["category"],
            "cuisine_type": template["cuisine_type"],
            "healthy_score": str(healthy_score),
            "price_range": price_range,
            "phone": phone,
            "website": website
        }
        
        new_restaurants.append(row)
        current_id += 1

    # Combine existing and new
    all_restaurants = existing_restaurants + new_restaurants
    
    # Save back to CSV
    headers = [
        "id", "name", "name_ar", "city", "area", "address", "latitude", "longitude",
        "category", "cuisine_type", "healthy_score", "price_range", "phone", "website"
    ]
    
    temp_path = csv_path + ".temp"
    try:
        with open(temp_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for row in all_restaurants:
                cleaned_row = {k: v for k, v in row.items() if k in headers and k is not None}
                writer.writerow(cleaned_row)
        
        # Try to replace the original file
        if os.path.exists(csv_path):
            os.remove(csv_path)
        os.rename(temp_path, csv_path)
        print(f"Successfully wrote {len(all_restaurants)} records to {csv_path}.")
    except Exception as e:
        print(f"Error writing to file: {e}")
        if os.path.exists(temp_path):
            print(f"Note: Generated data has been saved to temporary file: {temp_path}")

if __name__ == "__main__":
    generate_data()
