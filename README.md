# Blender 5.2 Parçacık Laboratuvarı

Blender 5.2 LTS'te parçacık sistemlerini öğretmek için etkileşimli ders aracı.

**Canlı sayfa:** https://guercay.github.io/blender-parcacik-lab/

## İçerik

- **Yayıcı laboratuvarı:** Particle Properties alanları (Number, Lifetime, Normal, Gravity, Damp, Brownian, Collision) ile canlı simülasyon, sayısal analiz ve Blender'a yapıştırılabilir Python kodu.
- **Blender 5.2'de üç yol:** Klasik Particle System, Geometry Nodes Simulation Zone, deneysel XPBD çözücüsü.
- **Kuram ve ölçüm:** Doğum hızı, kararlı canlı sayısı ve tepe yüksekliği formülleri; Blender 5.2.5'te ölçülen değerlerle karşılaştırma.
- **Örnek betikler** (`betikler/` klasörü):
  | Dosya | Konu |
  |---|---|
  | `01_temel_yayici.py` | Kar yağışı: Emitter temel ayarları |
  | `02_kivilcim.py` | Kıvılcım fıskiyesi: hız, yerçekimi, ömür |
  | `03_cim_hair.py` | Hair türüyle çim, Children |
  | `04_gn_simulasyon.py` | Geometry Nodes Simulation Zone ile parçacık |
- **Mini test:** 6 sayısal soru.

## Betikleri çalıştırma

Blender 5.2 LTS > **Scripting** çalışma alanı > Text Editor > **New** > betiği yapıştırın > **Run Script**.
Betikler sahnedeki nesneleri silmez, yalnızca yeni nesne ekler. Dördü de Blender 5.2.5 LTS'te test edilmiştir.

## Not

Tarayıcıdaki simülasyon Newtonian fiziğin yaklaşık bir modelidir; Brownian ve çarpışma Blender'daki görüntüye benzer ama birebir aynı değildir.

Prof. Dr. Haşmet Gürçay · Hacettepe Üniversitesi
