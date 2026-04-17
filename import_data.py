import sys
import json
from datetime import datetime
from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry, CompareData
from scraper import VideoModelScraper

SAMPLE_DATA = {
    'providers': [
        {'name': 'alibaba', 'display_name': 'Alibaba', 'logo_url': None, 'website': None},
        {'name': 'bytedance_seed', 'display_name': 'ByteDance Seed', 'logo_url': None, 'website': None},
        {'name': 'klingai', 'display_name': 'KlingAI', 'logo_url': None, 'website': None},
        {'name': 'skywork_ai', 'display_name': 'Skywork AI', 'logo_url': None, 'website': None},
        {'name': 'xai', 'display_name': 'xAI', 'logo_url': None, 'website': None},
        {'name': 'vidu', 'display_name': 'Vidu', 'logo_url': None, 'website': None},
        {'name': 'google', 'display_name': 'Google', 'logo_url': None, 'website': None},
        {'name': 'pixverse', 'display_name': 'PixVerse', 'logo_url': None, 'website': None},
        {'name': 'runway', 'display_name': 'Runway', 'logo_url': None, 'website': None},
        {'name': 'luma_labs', 'display_name': 'Luma Labs', 'logo_url': None, 'website': None},
        {'name': 'minimax', 'display_name': 'MiniMax', 'logo_url': None, 'website': None},
        {'name': 'lightricks', 'display_name': 'Lightricks', 'logo_url': None, 'website': None},
        {'name': 'hugging_face', 'display_name': 'Hugging Face', 'logo_url': None, 'website': None},
        {'name': 'pika_art', 'display_name': 'Pika Art', 'logo_url': None, 'website': None},
        {'name': 'tencent', 'display_name': 'Tencent', 'logo_url': None, 'website': None},
        {'name': 'openai', 'display_name': 'OpenAI', 'logo_url': None, 'website': None},
    ],
    'models': [
        {'name': 'happy_horse_1_0', 'display_name': 'HappyHorse-1.0', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'dreamina_seedance_2_0_720p', 'display_name': 'Dreamina Seedance 2.0 720p', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_1080p_pro', 'display_name': 'Kling 3.0 1080p (Pro)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_720p_standard', 'display_name': 'Kling 3.0 720p (Standard)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_omni_1080p_pro', 'display_name': 'Kling 3.0 Omni 1080p (Pro)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_omni_720p_standard', 'display_name': 'Kling 3.0 Omni 720p (Standard)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'skyreels_v4', 'display_name': 'SkyReels V4', 'provider_name': 'Skywork AI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'vidu_q2', 'display_name': 'Vidu Q2', 'provider_name': 'Vidu', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'vidu_q3_pro', 'display_name': 'Vidu Q3 Pro', 'provider_name': 'Vidu', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'veo_2', 'display_name': 'Veo 2', 'provider_name': 'Google', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'pixverse_v6', 'display_name': 'PixVerse V6', 'provider_name': 'PixVerse', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'ltx_2_fast', 'display_name': 'LTX-2 Fast', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_pro', 'display_name': 'LTX-2 Pro', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_3_fast', 'display_name': 'LTX-2.3 Fast', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_3_pro', 'display_name': 'LTX-2.3 Pro', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'sora_2_december', 'display_name': 'Sora 2 (December)', 'provider_name': 'OpenAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'sora_2_pro', 'display_name': 'Sora 2 Pro', 'provider_name': 'OpenAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'wan_2_1_14b', 'display_name': 'Wan 2.1 14B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_2_5b', 'display_name': 'Wan 2.2 5B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_2_a14b', 'display_name': 'Wan 2.2 A14B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_5_preview', 'display_name': 'Wan 2.5 Preview', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'hunyuan_video_1_5', 'display_name': 'HunyuanVideo-1.5', 'provider_name': 'Tencent', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'hailuo_2_3', 'display_name': 'Hailuo 2.3', 'provider_name': 'MiniMax', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'p_video', 'display_name': 'P-Video', 'provider_name': 'Pika Art', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_0', 'display_name': 'Seedance 1.0', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_0_mini', 'display_name': 'Seedance 1.0 Mini', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_5_pro', 'display_name': 'Seedance 1.5 pro', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'grok_imagine_video', 'display_name': 'grok-imagine-video', 'provider_name': 'xAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
    ],
    'leaderboard_t2v_no_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1361, 'elo_rank': 1},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1268, 'elo_rank': 2},
        {'model_display': 'Kling 3.0 1080p (Pro)', 'elo_score': 1247, 'elo_rank': 3},
        {'model_display': 'SkyReels V4', 'elo_score': 1234, 'elo_rank': 4},
        {'model_display': 'Vidu Q2', 'elo_score': 1232, 'elo_rank': 5},
        {'model_display': 'Veo 2', 'elo_score': 1230, 'elo_rank': 6},
        {'model_display': 'PixVerse V6', 'elo_score': 1223, 'elo_rank': 7},
        {'model_display': 'Vidu Q3 Pro', 'elo_score': 1221, 'elo_rank': 8},
        {'model_display': 'Kling 3.0 720p (Standard)', 'elo_score': 1217, 'elo_rank': 9},
        {'model_display': 'Wan 2.5 Preview', 'elo_score': 1217, 'elo_rank': 10},
        {'model_display': 'HunyuanVideo-1.5', 'elo_score': 1216, 'elo_rank': 11},
        {'model_display': 'Hailuo 2.3', 'elo_score': 1212, 'elo_rank': 12},
        {'model_display': 'P-Video', 'elo_score': 1212, 'elo_rank': 13},
        {'model_display': 'Seedance 1.5 pro', 'elo_score': 1208, 'elo_rank': 14},
        {'model_display': 'Seedance 1.0', 'elo_score': 1207, 'elo_rank': 15},
    ],
    'leaderboard_t2v_with_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1225, 'elo_rank': 1},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1221, 'elo_rank': 2},
        {'model_display': 'SkyReels V4', 'elo_score': 1135, 'elo_rank': 3},
        {'model_display': 'Kling 3.0 Omni 1080p (Pro)', 'elo_score': 1101, 'elo_rank': 4},
        {'model_display': 'Kling 3.0 Omni 720p (Standard)', 'elo_score': 1099, 'elo_rank': 5},
        {'model_display': 'LTX-2.3 Fast', 'elo_score': 970, 'elo_rank': 6},
        {'model_display': 'LTX-2.3 Pro', 'elo_score': 951, 'elo_rank': 7},
        {'model_display': 'LTX-2 Fast', 'elo_score': 933, 'elo_rank': 8},
        {'model_display': 'LTX-2 Pro', 'elo_score': 863, 'elo_rank': 9},
    ],
    'compare_data': [
        {'model_display': 'HappyHorse-1.0', 'data_type': 'elo', 'value': 1361},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'data_type': 'elo', 'value': 1268},
        {'model_display': 'Kling 3.0 1080p (Pro)', 'data_type': 'elo', 'value': 1247},
        {'model_display': 'SkyReels V4', 'data_type': 'elo', 'value': 1234},
        {'model_display': 'Vidu Q2', 'data_type': 'elo', 'value': 1232},
        {'model_display': 'Veo 2', 'data_type': 'elo', 'value': 1230},
        {'model_display': 'PixVerse V6', 'data_type': 'elo', 'value': 1223},
        {'model_display': 'Vidu Q3 Pro', 'data_type': 'elo', 'value': 1221},
        {'model_display': 'Kling 3.0 720p (Standard)', 'data_type': 'elo', 'value': 1217},
    ]
}

def get_or_create_provider(provider_name: str) -> Provider:
    provider = Provider.query.filter_by(display_name=provider_name).first()
    if not provider:
        provider = Provider.query.filter_by(name=provider_name.lower().replace(' ', '_')).first()
    if not provider:
        provider = Provider(
            name=provider_name.lower().replace(' ', '_'),
            display_name=provider_name
        )
        db.session.add(provider)
        db.session.commit()
    return provider

def get_model_by_display_name(display_name: str) -> Model:
    return Model.query.filter_by(display_name=display_name).first()

def import_sample_data():
    print("Importing sample data...")
    
    print("  - Importing providers...")
    for p_data in SAMPLE_DATA['providers']:
        existing = Provider.query.filter_by(name=p_data['name']).first()
        if not existing:
            provider = Provider(
                name=p_data['name'],
                display_name=p_data['display_name'],
                logo_url=p_data.get('logo_url'),
                website=p_data.get('website')
            )
            db.session.add(provider)
    db.session.commit()
    
    print("  - Importing models...")
    for m_data in SAMPLE_DATA['models']:
        existing = Model.query.filter_by(name=m_data['name']).first()
        if not existing:
            provider = get_or_create_provider(m_data['provider_name'])
            model = Model(
                provider_id=provider.id,
                name=m_data['name'],
                display_name=m_data['display_name'],
                model_type=m_data.get('model_type', 't2v'),
                is_open_weight=m_data.get('is_open_weight', False),
                supports_audio=m_data.get('supports_audio', False)
            )
            db.session.add(model)
    db.session.commit()
    
    print("  - Importing T2V no audio leaderboard...")
    for entry in SAMPLE_DATA['leaderboard_t2v_no_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='t2v',
                with_audio=False
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='t2v',
                    with_audio=False,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("  - Importing T2V with audio leaderboard...")
    for entry in SAMPLE_DATA['leaderboard_t2v_with_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='t2v',
                with_audio=True
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='t2v',
                    with_audio=True,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("  - Importing compare data...")
    for entry in SAMPLE_DATA['compare_data']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = CompareData.query.filter_by(
                model_id=model.id,
                category='t2v',
                with_audio=False,
                data_type=entry['data_type']
            ).first()
            if not existing:
                new_entry = CompareData(
                    model_id=model.id,
                    category='t2v',
                    with_audio=False,
                    data_type=entry['data_type'],
                    value=entry.get('value')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("Sample data imported successfully!")

def scrape_and_import(headless: bool = True):
    print("Starting scraper...")
    
    scraper = VideoModelScraper(headless=headless)
    
    try:
        print("Scraping data from website...")
        results = scraper.scrape_all()
        
        print("Importing scraped data to database...")
        
        print("  - Providers...")
        for p_data in results.get('providers', []):
            existing = Provider.query.filter_by(name=p_data['name']).first()
            if not existing:
                provider = Provider(
                    name=p_data['name'],
                    display_name=p_data.get('display_name', p_data['name']),
                    logo_url=p_data.get('logo_url'),
                    website=p_data.get('website'),
                    description=p_data.get('description')
                )
                db.session.add(provider)
        db.session.commit()
        
        print("  - Models...")
        for m_data in results.get('models', []):
            existing = Model.query.filter_by(name=m_data['name']).first()
            if not existing:
                provider = get_or_create_provider(m_data.get('provider', 'Unknown'))
                model = Model(
                    provider_id=provider.id,
                    name=m_data['name'],
                    display_name=m_data.get('display_name', m_data['name']),
                    model_type=m_data.get('model_type'),
                    is_open_weight=m_data.get('is_open_weight', False),
                    supports_audio=m_data.get('supports_audio', False)
                )
                db.session.add(model)
        db.session.commit()
        
        print("  - Leaderboard entries...")
        for category, entries in results.get('leaderboard', {}).items():
            with_audio = 'with_audio' in category
            cat = 't2v' if 't2v' in category else 'i2v'
            
            for entry in entries:
                model_display = entry.get('model_name')
                if model_display:
                    model = get_model_by_display_name(model_display)
                    if not model:
                        provider = get_or_create_provider(entry.get('provider', 'Unknown'))
                        model = Model(
                            provider_id=provider.id,
                            name=model_display.lower().replace(' ', '_').replace('-', '_'),
                            display_name=model_display,
                            model_type=cat,
                            is_open_weight=entry.get('is_open_weight', False),
                            supports_audio=with_audio
                        )
                        db.session.add(model)
                        db.session.commit()
                    
                    if model:
                        existing = LeaderboardEntry.query.filter_by(
                            model_id=model.id,
                            category=cat,
                            with_audio=with_audio
                        ).first()
                        if not existing:
                            new_entry = LeaderboardEntry(
                                model_id=model.id,
                                category=cat,
                                with_audio=with_audio,
                                elo_score=entry.get('elo_score'),
                                elo_rank=entry.get('elo_rank'),
                                generation_time=entry.get('generation_time'),
                                price_per_minute=entry.get('price_per_minute')
                            )
                            db.session.add(new_entry)
        db.session.commit()
        
        print("Scraped data imported successfully!")
        return results
        
    except Exception as e:
        print(f"Error during scraping: {e}")
        import traceback
        traceback.print_exc()
        return None
    finally:
        scraper.close()

if __name__ == '__main__':
    app = create_app('development')
    
    with app.app_context():
        db.create_all()
        
        if len(sys.argv) > 1 and sys.argv[1] == '--scrape':
            headless = '--no-headless' not in sys.argv
            scrape_and_import(headless=headless)
        else:
            import_sample_data()
        
        print("\nImport completed!")
