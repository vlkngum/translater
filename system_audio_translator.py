#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistem Sesleri Çeviri Uygulaması
Gerçek sistem seslerini yakalayıp Whisper ile çeviren Python uygulaması
"""

import sounddevice as sd
import numpy as np
import whisper
import threading
import time
import queue
from googletrans import Translator
import argparse
import sys

class SystemAudioTranslator:
    def __init__(self, model_size="base", sample_rate=16000, chunk_duration=5):
        self.model_size = model_size
        self.sample_rate = sample_rate
        self.chunk_duration = chunk_duration
        self.chunk_samples = int(sample_rate * chunk_duration)
        self.audio_queue = queue.Queue()
        self.translator = Translator()
        
        print(f"🤖 Whisper modeli yükleniyor ({model_size}). Bu işlem biraz sürebilir...")
        self.model = whisper.load_model(model_size)
        print("✅ Model yüklendi!")
        
        self.is_recording = False
        self.target_language = "tr"
        self.source_language = "auto"
        
    def list_audio_devices(self):
        """Mevcut ses cihazlarını listele"""
        print("\n🎵 Mevcut Ses Cihazları:")
        print("=" * 50)
        devices = sd.query_devices()
        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                print(f"ID: {i:2d} | Cihaz Adı: {device['name']} [Giriş]")
        print("=" * 50)
    
    def audio_callback(self, indata, frames, time, status):
        """Ses yakalama callback fonksiyonu"""
        if status:
            print(f"⚠️ Ses yakalama hatası: {status}", file=sys.stderr)
        self.audio_queue.put(indata.copy())
    
    def process_audio_chunk(self, audio_data):
        """Ses chunk'ını işle ve çevir"""
        try:
            audio_np = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0
            
            result = self.model.transcribe(audio_np, language=self.source_language if self.source_language != "auto" else None)
            text = result["text"].strip()
            
            if text:
                timestamp = time.strftime('%H:%M:%S')
                print(f"\n🎤 [{timestamp}] Algılanan Metin: {text}")
                
                if self.target_language != self.source_language:
                    translation = self.translator.translate(text, dest=self.target_language)
                    translated_text = translation.text
                    print(f"🌐 [{timestamp}] Çeviri ({self.target_language}): {translated_text}")

        except Exception as e:
            print(f"❌ İşleme hatası: {e}", file=sys.stderr)
    
    def audio_processor_thread(self):
        """Ses işleme thread'i"""
        audio_buffer = bytearray()
        
        while self.is_recording:
            try:
                audio_chunk = self.audio_queue.get(timeout=1.0)
                audio_buffer.extend(audio_chunk)
                
                if len(audio_buffer) >= self.chunk_samples * 2: # 16-bit PCM için *2
                    chunk_to_process = audio_buffer[:self.chunk_samples * 2]
                    audio_buffer = audio_buffer[self.chunk_samples * 2:]
                    self.process_audio_chunk(chunk_to_process)
            except queue.Empty:
                continue
            except Exception as e:
                print(f"❌ Thread hatası: {e}", file=sys.stderr)
                break
    
    def start_recording(self, input_device=None):
        try:
            device_info = sd.query_devices(device=input_device)
            self.sample_rate = int(device_info['default_samplerate'])
            
            print(f"\n🎧 Kayıt başlatılıyor...")
            print(f" Cihaz: {device_info['name']}")
            print(f" Örnekleme Hızı: {self.sample_rate} Hz")
            print(f" Hedef Dil: {self.target_language}")
            print("="*50)
            print("🎤 SİSTEM SESLERİ DİNLENİYOR... (Çıkmak için Ctrl+C)")
            print("="*50)
            
            self.is_recording = True
            
            processor_thread = threading.Thread(target=self.audio_processor_thread)
            processor_thread.daemon = True
            processor_thread.start()
            
            with sd.InputStream(
                samplerate=self.sample_rate,
                device=input_device,
                channels=1,
                dtype='int16',
                callback=self.audio_callback
            ):
                while self.is_recording:
                    time.sleep(0.1)
        except KeyboardInterrupt:
            self.stop_recording()
        except Exception as e:
            print(f"❌ Kayıt başlatma hatası: {e}", file=sys.stderr)
            self.stop_recording()
    
    def stop_recording(self):
        print("\n\n⏹️ Kayıt durduruluyor...")
        self.is_recording = False
        print("✅ Kayıt durduruldu!")
    
    def set_languages(self, source_lang="auto", target_lang="tr"):
        self.source_language = source_lang
        self.target_language = target_lang

def main():
    parser = argparse.ArgumentParser(description="Sistem Seslerini Whisper ile Yazıya Dökme")
    parser.add_argument("--model", default="base", choices=["tiny", "base", "small", "medium", "large"], help="Whisper model boyutu")
    parser.add_argument("--source_lang", default="auto", help="Kaynak dil (örn: 'en', 'tr'). 'auto' otomatik algılar.")
    parser.add_argument("--target_lang", default="tr", help="Hedef çeviri dili (örn: 'en', 'tr').")
    parser.add_argument("--device", type=int, help="Kullanılacak giriş cihazının ID'si. Belirtilmezse varsayılan kullanılır.")
    parser.add_argument("--list_devices", action="store_true", help="Mevcut ses cihazlarını listeler ve çıkar.")
    
    args = parser.parse_args()
    app = SystemAudioTranslator(model_size=args.model)
    
    if args.list_devices:
        app.list_audio_devices()
        sys.exit(0)
    
    app.set_languages(args.source_lang, args.target_lang)
    
    input_device_id = args.device
    if input_device_id is None:
        app.list_audio_devices()
        try:
            input_device_id = int(input("Lütfen 'Stereo Mix' veya benzeri bir cihazın ID'sini girin: "))
        except ValueError:
            print("Geçersiz ID. Çıkılıyor.")
            sys.exit(1)

    app.start_recording(input_device=input_device_id)

if __name__ == "__main__":
    main()