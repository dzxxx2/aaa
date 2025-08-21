from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import json

# Mevcut klasörü hem "template" hem "static" olarak kullanıyoruz
app = Flask(
    __name__,
    template_folder='.',
    static_folder='.',
    static_url_path=''  # /styles.css, /script.js, /favicon.ico doğrudan kökten servis edilir
)

# Tracking veritabanı - gerçek uygulamada bu PostgreSQL/MongoDB olabilir
TRACKING_DATABASE = {
    'ABCD1234567': {
        'container': 'ABCD1234567',
        'vessel': 'Ocean Pioneer',
        'route': 'İstanbul → Hamburg',
        'status': 'transit',
        'progress': 65,
        'eta': '2025-08-28',
        'temperature': 4.2,  # Soğuk konteyner için
        'humidity': 45,
        'location': {
            'lat': 41.0082,
            'lng': 28.9784,
            'current': 'Akdeniz - Malta açıkları'
        },
        'timeline': [
            {'status': 'Yükleme Tamamlandı', 'location': 'İstanbul Limanı', 'date': '2025-08-18 14:30', 'completed': True},
            {'status': 'Gemi Hareket Etti', 'location': 'İstanbul', 'date': '2025-08-19 08:15', 'completed': True},
            {'status': 'Çanakkale Boğazı', 'location': 'Çanakkale', 'date': '2025-08-19 18:45', 'completed': True},
            {'status': 'Akdeniz Transit', 'location': 'Akdeniz', 'date': '2025-08-21 12:00', 'completed': True},
            {'status': 'Gibraltar Boğazı', 'location': 'Gibraltar', 'date': '2025-08-23 09:30', 'completed': False},
            {'status': 'Hamburg Yaklaşımı', 'location': 'Kuzey Denizi', 'date': '2025-08-27 16:00', 'completed': False},
            {'status': 'Varış ve Boşaltma', 'location': 'Hamburg Limanı', 'date': '2025-08-28 10:00', 'completed': False}
        ]
    },
    'EFGH7890123': {
        'container': 'EFGH7890123',
        'vessel': 'Maritime Express',
        'route': 'Mersin → Rotterdam',
        'status': 'loading',
        'progress': 15,
        'eta': '2025-09-02',
        'temperature': 22.1,
        'humidity': 62,
        'location': {
            'lat': 36.8121,
            'lng': 34.6415,
            'current': 'Mersin Limanı'
        },
        'timeline': [
            {'status': 'Konteyner Kabul', 'location': 'Mersin Limanı', 'date': '2025-08-21 09:00', 'completed': True},
            {'status': 'Gümrükleme', 'location': 'Mersin', 'date': '2025-08-21 15:30', 'completed': True},
            {'status': 'Yükleme Bekliyor', 'location': 'Mersin Limanı', 'date': '2025-08-22 08:00', 'completed': False},
            {'status': 'Gemi Hareket', 'location': 'Mersin', 'date': '2025-08-23 10:00', 'completed': False}
        ]
    },
    'IJKL4567890': {
        'container': 'IJKL4567890',
        'vessel': 'Blue Horizon',
        'route': 'İzmir → Venedik',
        'status': 'delivered',
        'progress': 100,
        'eta': '2025-08-20',
        'temperature': 18.5,
        'humidity': 58,
        'location': {
            'lat': 45.4408,
            'lng': 12.3155,
            'current': 'Venedik Limanı'
        },
        'timeline': [
            {'status': 'Yükleme Tamamlandı', 'location': 'İzmir Limanı', 'date': '2025-08-15 10:00', 'completed': True},
            {'status': 'Gemi Hareket Etti', 'location': 'İzmir', 'date': '2025-08-15 16:30', 'completed': True},
            {'status': 'Ege Denizi Transit', 'location': 'Ege Denizi', 'date': '2025-08-16 08:00', 'completed': True},
            {'status': 'Adriyatik Girişi', 'location': 'Adriyatik', 'date': '2025-08-18 14:20', 'completed': True},
            {'status': 'Venedik Yaklaşımı', 'location': 'Venedik Kanalı', 'date': '2025-08-20 09:15', 'completed': True},
            {'status': 'Varış ve Boşaltma', 'location': 'Venedik Limanı', 'date': '2025-08-20 15:45', 'completed': True},
            {'status': 'Teslim Edildi', 'location': 'Venedik Depo', 'date': '2025-08-20 18:30', 'completed': True}
        ]
    },
    'MNOP1234567': {
        'container': 'MNOP1234567',
        'vessel': 'Swift Carrier',
        'route': 'Trabzon → Sochi',
        'status': 'transit',
        'progress': 80,
        'eta': '2025-08-22',
        'temperature': 25.3,
        'humidity': 71,
        'location': {
            'lat': 41.1171,
            'lng': 39.3755,
            'current': 'Karadeniz - Sochi yaklaşımı'
        },
        'timeline': [
            {'status': 'Yükleme Tamamlandı', 'location': 'Trabzon Limanı', 'date': '2025-08-20 11:00', 'completed': True},
            {'status': 'Gemi Hareket Etti', 'location': 'Trabzon', 'date': '2025-08-20 14:45', 'completed': True},
            {'status': 'Karadeniz Transit', 'location': 'Karadeniz', 'date': '2025-08-21 08:30', 'completed': True},
            {'status': 'Sochi Yaklaşımı', 'location': 'Sochi Kıyıları', 'date': '2025-08-22 06:00', 'completed': False},
            {'status': 'Varış ve Boşaltma', 'location': 'Sochi Limanı', 'date': '2025-08-22 12:00', 'completed': False}
        ]
    }
}

# Gerçek zamanlı istatistikler
LIVE_STATS = {
    'active_shipments': 128,
    'on_time_delivery': 98,
    'covered_ports': 64,
    'monthly_shipments': 1200,
    'fleet_utilization': 87,
    'fuel_efficiency': 94
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tracking/<tracking_number>')
def get_tracking_info(tracking_number):
    """Takip numarası ile sevkiyat bilgilerini getir"""
    tracking_number = tracking_number.upper().strip()
    
    if tracking_number in TRACKING_DATABASE:
        shipment = TRACKING_DATABASE[tracking_number].copy()
        
        # Son güncelleme zamanını ekle
        shipment['last_updated'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        return jsonify({
            'success': True,
            'data': shipment
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Sevkiyat bulunamadı',
            'message': f'"{tracking_number}" numaralı sevkiyat sistemimizde bulunamadı.'
        }), 404

@app.route('/api/tracking/suggestions')
def get_tracking_suggestions():
    """Takip numarası önerilerini getir"""
    suggestions = []
    for container_id, data in TRACKING_DATABASE.items():
        suggestions.append({
            'container': container_id,
            'route': data['route'],
            'vessel': data['vessel'],
            'status': data['status']
        })
    
    return jsonify({
        'success': True,
        'suggestions': suggestions
    })

@app.route('/api/stats/live')
def get_live_stats():
    """Canlı istatistikleri getir"""
    import random
    
    # Gerçek zamanlı varyasyonlar ekle
    stats = LIVE_STATS.copy()
    stats['active_shipments'] += random.randint(-5, 5)
    stats['on_time_delivery'] = random.choice([97, 98, 98, 99])  # Ağırlıklı rastgele
    
    return jsonify({
        'success': True,
        'stats': stats,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/fleet/status')
def get_fleet_status():
    """Filo durumu bilgilerini getir"""
    fleet_data = {
        'vessels': [
            {
                'name': 'Ocean Pioneer',
                'type': 'Smart Konteyner Gemisi',
                'status': 'active',
                'location': 'Akdeniz',
                'utilization': 85,
                'next_port': 'Hamburg',
                'eta': '2025-08-28'
            },
            {
                'name': 'Maritime Express',
                'type': 'Hybrid Hızlı Kargo Gemisi',
                'status': 'loading',
                'location': 'Mersin Limanı',
                'utilization': 60,
                'next_port': 'Rotterdam',
                'eta': '2025-09-02'
            },
            {
                'name': 'Blue Horizon',
                'type': 'Multi-Purpose Autonomous Vessel',
                'status': 'maintenance',
                'location': 'İstanbul Tersane',
                'utilization': 0,
                'next_port': 'İzmir',
                'eta': '2025-08-25'
            },
            {
                'name': 'Swift Carrier',
                'type': 'Electric Feeder Vessel',
                'status': 'active',
                'location': 'Karadeniz',
                'utilization': 95,
                'next_port': 'Sochi',
                'eta': '2025-08-22'
            }
        ],
        'summary': {
            'total_vessels': 4,
            'active_vessels': 2,
            'average_utilization': 60,
            'maintenance_vessels': 1
        }
    }
    
    return jsonify({
        'success': True,
        'fleet': fleet_data,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/weather/<location>')
def get_weather_info(location):
    """Lokasyon bazlı hava durumu bilgisi (simulated)"""
    weather_data = {
        'istanbul': {'temp': 24, 'condition': 'Açık', 'wind': '15 km/h', 'visibility': '10 km'},
        'hamburg': {'temp': 18, 'condition': 'Bulutlu', 'wind': '22 km/h', 'visibility': '8 km'},
        'mersin': {'temp': 28, 'condition': 'Güneşli', 'wind': '12 km/h', 'visibility': '15 km'},
        'rotterdam': {'temp': 16, 'condition': 'Yağmurlu', 'wind': '28 km/h', 'visibility': '5 km'}
    }
    
    location = location.lower()
    if location in weather_data:
        return jsonify({
            'success': True,
            'weather': weather_data[location],
            'location': location.title()
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Lokasyon bulunamadı'
        }), 404

@app.route('/api/notifications')
def get_notifications():
    """Sistem bildirimleri"""
    notifications = [
        {
            'id': 1,
            'type': 'info',
            'title': 'Sistem Güncellemesi',
            'message': 'Takip sistemi güncellendi. Yeni özellikler aktif.',
            'timestamp': '2025-08-21 10:30'
        },
        {
            'id': 2,
            'type': 'warning',
            'title': 'Hava Durumu Uyarısı',
            'message': 'Akdeniz\'de kuvvetli rüzgar bekleniyor.',
            'timestamp': '2025-08-21 08:15'
        },
        {
            'id': 3,
            'type': 'success',
            'title': 'Başarılı Teslimat',
            'message': 'IJKL4567890 numaralı sevkiyat teslim edildi.',
            'timestamp': '2025-08-20 18:30'
        }
    ]
    
    return jsonify({
        'success': True,
        'notifications': notifications
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint bulunamadı',
        'message': 'İstediğiniz kaynak mevcut değil.'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Sunucu hatası',
        'message': 'Bir hata oluştu. Lütfen daha sonra tekrar deneyin.'
    }), 500

if __name__ == '__main__':
    # Geliştirme için
    app.run(host='0.0.0.0', port=5000, debug=True)