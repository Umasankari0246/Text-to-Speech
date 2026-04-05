from gtts import gTTS
text = "Hi, njan kurachu neram kalichu vilikkum. Njan oru python script aanu ezhuthunnathu. Njan oru text to speech converter aanu. Njan oru text fileil ninnum text eduthu, athu audio fileil convert cheyyum. Njan oru mp3 fileil save cheyyum. Njan oru audio playeril play cheyyum."
tts = gTTS(text=text)
tts.save("hello.mp3")
print("output saved as audio.mp3")


#py -3.12 -m pip install gTTS