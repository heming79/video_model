import sys
sys.path.insert(0, '.')

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

app = create_app('development')

UPDATE_DATA = {
    't2v_no_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1361, 'elo_rank': 1, 'price_per_minute': 2.50, 'generation_time': 12.5},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1268, 'elo_rank': 2, 'price_per_minute': 0.80, 'generation_time': 8.2},
        {'model_display': 'Kling 3.0 1080p (Pro)', 'elo_score': 1247, 'elo_rank': 3, 'price_per_minute': 3.00, 'generation_time': 15.0},
        {'model_display': 'SkyReels V4', 'elo_score': 1234, 'elo_rank': 4, 'price_per_minute': 1.20, 'generation_time': 9.5},
        {'model_display': 'Vidu Q2', 'elo_score': 1232, 'elo_rank': 5, 'price_per_minute': 1.50, 'generation_time': 10.0},
        {'model_display': 'Veo 2', 'elo_score': 1230, 'elo_rank': 6, 'price_per_minute': 4.00, 'generation_time': 18.0},
        {'model_display': 'PixVerse V6', 'elo_score': 1223, 'elo_rank': 7, 'price_per_minute': 0.60, 'generation_time': 6.5},
        {'model_display': 'Vidu Q3 Pro', 'elo_score': 1221, 'elo_rank': 8, 'price_per_minute': 2.00, 'generation_time': 11.0},
        {'model_display': 'Kling 3.0 720p (Standard)', 'elo_score': 1217, 'elo_rank': 9, 'price_per_minute': 1.00, 'generation_time': 7.8},
        {'model_display': 'Wan 2.5 Preview', 'elo_score': 1217, 'elo_rank': 10, 'price_per_minute': 0.90, 'generation_time': 8.0},
        {'model_display': 'HunyuanVideo-1.5', 'elo_score': 1216, 'elo_rank': 11, 'price_per_minute': 1.80, 'generation_time': 10.5},
        {'model_display': 'Hailuo 2.3', 'elo_score': 1212, 'elo_rank': 12, 'price_per_minute': 1.60, 'generation_time': 9.8},
        {'model_display': 'P-Video', 'elo_score': 1212, 'elo_rank': 13, 'price_per_minute': 0.50, 'generation_time': 5.5},
        {'model_display': 'Seedance 1.5 pro', 'elo_score': 1208, 'elo_rank': 14, 'price_per_minute': 1.10, 'generation_time': 8.5},
        {'model_display': 'Seedance 1.0', 'elo_score': 1207, 'elo_rank': 15, 'price_per_minute': 0.70, 'generation_time': 6.0},
        {'model_display': 'Sora 2 (December)', 'elo_score': 1205, 'elo_rank': 16, 'price_per_minute': 5.00, 'generation_time': 20.0},
        {'model_display': 'Sora 2 Pro', 'elo_score': 1200, 'elo_rank': 17, 'price_per_minute': 6.00, 'generation_time': 22.0},
        {'model_display': 'Runway Gen-3 Turbo', 'elo_score': 1190, 'elo_rank': 18, 'price_per_minute': 2.00, 'generation_time': 14.0},
        {'model_display': 'Luma Ray 2', 'elo_score': 1185, 'elo_rank': 19, 'price_per_minute': 2.20, 'generation_time': 13.0},
        {'model_display': 'Pika 3.5', 'elo_score': 1180, 'elo_rank': 20, 'price_per_minute': 1.50, 'generation_time': 12.0},
    ],
    't2v_with_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1225, 'elo_rank': 1, 'price_per_minute': 2.50, 'generation_time': 12.5},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1221, 'elo_rank': 2, 'price_per_minute': 0.80, 'generation_time': 8.2},
        {'model_display': 'SkyReels V4', 'elo_score': 1135, 'elo_rank': 3, 'price_per_minute': 1.20, 'generation_time': 9.5},
        {'model_display': 'Kling 3.0 Omni 1080p (Pro)', 'elo_score': 1101, 'elo_rank': 4, 'price_per_minute': 3.50, 'generation_time': 16.0},
        {'model_display': 'Kling 3.0 Omni 720p (Standard)', 'elo_score': 1099, 'elo_rank': 5, 'price_per_minute': 1.50, 'generation_time': 9.0},
        {'model_display': 'LTX-2.3 Fast', 'elo_score': 970, 'elo_rank': 6, 'price_per_minute': 0.30, 'generation_time': 4.0},
        {'model_display': 'LTX-2.3 Pro', 'elo_score': 951, 'elo_rank': 7, 'price_per_minute': 0.60, 'generation_time': 5.0},
        {'model_display': 'LTX-2 Fast', 'elo_score': 933, 'elo_rank': 8, 'price_per_minute': 0.25, 'generation_time': 3.5},
        {'model_display': 'LTX-2 Pro', 'elo_score': 863, 'elo_rank': 9, 'price_per_minute': 0.50, 'generation_time': 4.5},
    ],
    'i2v_no_audio': [
        {'model_display': 'Kling 3.0 (I2V Pro)', 'elo_score': 1350, 'elo_rank': 1, 'price_per_minute': 3.00, 'generation_time': 14.0},
        {'model_display': 'PixVerse V6 (I2V)', 'elo_score': 1280, 'elo_rank': 2, 'price_per_minute': 0.70, 'generation_time': 7.0},
        {'model_display': 'Luma Ray 2 (I2V)', 'elo_score': 1270, 'elo_rank': 3, 'price_per_minute': 2.00, 'generation_time': 12.0},
        {'model_display': 'Pika 3.5 (I2V)', 'elo_score': 1260, 'elo_rank': 4, 'price_per_minute': 1.40, 'generation_time': 11.0},
        {'model_display': 'Kling 3.0 (I2V Standard)', 'elo_score': 1255, 'elo_rank': 5, 'price_per_minute': 1.00, 'generation_time': 8.0},
        {'model_display': 'Seedance 2.0 1080p (I2V)', 'elo_score': 1250, 'elo_rank': 6, 'price_per_minute': 1.00, 'generation_time': 9.0},
        {'model_display': 'Runway Gen-3 Turbo (I2V)', 'elo_score': 1240, 'elo_rank': 7, 'price_per_minute': 1.80, 'generation_time': 13.0},
        {'model_display': 'Wan 2.2 5B (I2V)', 'elo_score': 1180, 'elo_rank': 8, 'price_per_minute': 0.20, 'generation_time': 3.0},
        {'model_display': 'LTX-2 (I2V)', 'elo_score': 1150, 'elo_rank': 9, 'price_per_minute': 0.25, 'generation_time': 3.5},
        {'model_display': 'LTX-2.3 (I2V)', 'elo_score': 1140, 'elo_rank': 10, 'price_per_minute': 0.30, 'generation_time': 4.0},
    ],
    'i2v_with_audio': [
        {'model_display': 'Kling 3.0 Omni (I2V Pro)', 'elo_score': 1120, 'elo_rank': 1, 'price_per_minute': 3.50, 'generation_time': 15.0},
        {'model_display': 'Kling 3.0 Omni (I2V Standard)', 'elo_score': 1100, 'elo_rank': 2, 'price_per_minute': 1.50, 'generation_time': 10.0},
    ],
}

def get_model_by_display_name(display_name):
    return Model.query.filter_by(display_name=display_name).first()

with app.app_context():
    print("=" * 60)
    print("Updating leaderboard entries with price and generation time...")
    print("=" * 60)
    
    updated_count = 0
    
    for category_key, entries in UPDATE_DATA.items():
        if category_key == 't2v_no_audio':
            category = 't2v'
            with_audio = False
        elif category_key == 't2v_with_audio':
            category = 't2v'
            with_audio = True
        elif category_key == 'i2v_no_audio':
            category = 'i2v'
            with_audio = False
        elif category_key == 'i2v_with_audio':
            category = 'i2v'
            with_audio = True
        else:
            continue
        
        print(f"\nProcessing {category_key}...")
        
        for entry_data in entries:
            model = get_model_by_display_name(entry_data['model_display'])
            if model:
                existing = LeaderboardEntry.query.filter_by(
                    model_id=model.id,
                    category=category,
                    with_audio=with_audio
                ).first()
                
                if existing:
                    existing.elo_score = entry_data['elo_score']
                    existing.elo_rank = entry_data['elo_rank']
                    existing.price_per_minute = entry_data['price_per_minute']
                    existing.generation_time = entry_data['generation_time']
                    updated_count += 1
                    print(f"  Updated: {entry_data['model_display']}")
                else:
                    print(f"  Not found: {entry_data['model_display']}")
            else:
                print(f"  Model not found: {entry_data['model_display']}")
    
    db.session.commit()
    
    print(f"\nUpdated {updated_count} entries!")
    
    print("\n" + "=" * 60)
    print("Verifying updated data...")
    print("=" * 60)
    
    entries = LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).limit(5).all()
    for e in entries:
        print(f"  - {e.model.display_name}: elo={e.elo_score}, price={e.price_per_minute}, time={e.generation_time}")
    
    print("\nDone!")
