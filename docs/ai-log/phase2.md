# Faz 2 - AI Log

## AI'a Sorulan Sorular

### Soru 1
**Prompt:** "Oyuncuya dinamik olarak zirh, hiz bonusu gibi ozellikler eklemek istiyorum. Decorator pattern burada uygun mu, yoksa Adapter mi kullanmaliyim? Farkini acikla."

**AI Yaniti (Ozet):**
AI, Decorator pattern'in daha uygun oldugunu soyledi. Adapter mevcut bir arayuzu baska bir arayuze donusturmek icin kullanilir. Decorator ise mevcut nesneye yeni ozellikler eklemek icin kullanilir. Benim durumumda oyuncunun arayuzu degismiyor, sadece yeni yetenekler ekleniyor. Bu yuzden Decorator dogru secim.

### Soru 2
**Prompt:** "Oyun baslatma, entity olusturma gibi islemleri basitlestirmek icin Facade mi yoksa Mediator mi kullanmaliyim?"

**AI Yaniti (Ozet):**
AI Facade onerdi. Mediator nesneler arasi iletisimi yonetir, Facade ise karmasik alt sistemlere basit bir arayuz sunar. Benim durumumda Game, EntityFactory, Decorator'lar gibi alt sistemler var ve bunlara tek bir noktadan erismek istiyorum. Bu Facade'in tam kullanim alani.

## AI'in Yanlis/Eksik Onerdigi Sey

AI, Decorator sinifinda __getattr__ magic method kullanarak tum attribute erisimlerini otomatik olarak sarmalanan nesneye yonlendirmeyi onerdi. Bu Python'a ozgu bir trick ama kodu takip etmeyi zorlastiriyor. Ben bunun yerine attribute'lari constructor'da manuel olarak kopyalamayi tercih ettim. Daha fazla kod ama daha okunabilir ve debug edilmesi daha kolay.

## Ne Uyguladim

1. **Decorator Pattern:** EntityDecorator base class + ArmorDecorator, SpeedBoostDecorator, DamageBoostDecorator. Oyuncuya runtime'da dinamik ozellikler eklenebiliyor.
2. **Facade Pattern:** GameFacade sinifi ile oyun kurulumu, guclendiric ekleme ve oyun dongusu tek bir arayuzden yonetiliyor.
