// Data materi Studio Pelatihan TOEFL Ant. Semua contoh dan latihan orisinal.
window.TOEFL_PELATIHAN = {
  "program": {
    "itp": {
      "nama": "TOEFL ITP",
      "deskripsi": "Pelatihan TOEFL ITP ala diagnostic, skill bernomor per cluster, latihan, review, mini-test, complete test, dan post-test. Semua contoh dan latihan orisinal.",
      "section": [
        "Listening",
        "Structure & Written Expression",
        "Reading"
      ],
      "alur": [
        "Diagnostic pre-test",
        "Skill per cluster",
        "Latihan",
        "Review",
        "Mini-test",
        "Complete test (simulasi penuh)",
        "Post-test"
      ]
    },
    "ibt": {
      "nama": "TOEFL iBT format 2026",
      "deskripsi": "Pelatihan TOEFL iBT format 2026 dengan cluster Reading, Listening, Speaking, dan Writing. Latihan pilihan ganda speaking dan writing adalah persiapan; tugas penuh ada di simulasi iBT. Semua contoh dan latihan orisinal.",
      "section": [
        "Reading",
        "Listening",
        "Speaking",
        "Writing"
      ],
      "alur": [
        "Diagnostic pre-test",
        "Skill per cluster",
        "Latihan",
        "Review",
        "Mini-test",
        "Complete test (simulasi penuh)",
        "Post-test"
      ]
    }
  },
  "clusters": [
    {
      "id": "L-STRATEGI",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Strategi dasar Listening",
      "strategi": "Fokuskan perhatian pada baris terakhir percakapan karena di sanalah jawaban soal pendek biasanya berada. Jawaban yang benar hampir selalu memakai sinonim atau parafrase, bukan mengulang kata yang persis sama. Waspadai pilihan yang bunyinya mirip kata dalam dialog tetapi maknanya berbeda. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Woman: I thought the workshop began at nine. Man: It did, but the speaker arrived half an hour late. Question: When did the speaker arrive?",
        "langkah": [
          "Tangkap baris terakhir: speaker tiba setengah jam terlambat.",
          "Acara mulai pukul sembilan, jadi tiba pukul sembilan tiga puluh.",
          "Cari parafrase waktu itu pada pilihan."
        ],
        "jawaban": "At 9:30",
        "pembahasan": "Setengah jam setelah pukul 09.00 adalah 09.30."
      },
      "latihan": [
        {
          "id": "L-STRATEGI-1",
          "stimulus": "Man: Is the library book due today? Woman: No, I have until Friday to return it.",
          "stem": "What will the woman do on Friday?",
          "opts": [
            "Return the library book",
            "Borrow a new book",
            "Pay a library fine",
            "Meet the man at the library"
          ],
          "ans": 0,
          "exp": "Baris terakhir menyebut ia punya waktu sampai Jumat untuk mengembalikan buku."
        },
        {
          "id": "L-STRATEGI-2",
          "stimulus": "Woman: Hurry, our train leaves at seven thirty. Man: Actually, it has been delayed until eight.",
          "stem": "When will the train leave?",
          "opts": [
            "At 7:00",
            "At 7:30",
            "At 8:00",
            "At 8:30"
          ],
          "ans": 2,
          "exp": "Baris terakhir mengoreksi jadwal: kereta tertunda sampai pukul delapan."
        },
        {
          "id": "L-STRATEGI-3",
          "stimulus": "Man: The lecture was quite brief, wasn't it? Woman: Yes, it ended earlier than I expected.",
          "stem": "What does the man say about the lecture?",
          "opts": [
            "It was boring",
            "It was short",
            "It was difficult",
            "It was cancelled"
          ],
          "ans": 1,
          "exp": "Brief berarti singkat, diparafrasekan menjadi short; pilihan lain hanya mirip bunyi atau tidak disebut."
        }
      ]
    },
    {
      "id": "L-SIAPA-APA-DIMANA",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Siapa, apa, dan di mana",
      "strategi": "Tentukan dulu apa yang ditanyakan: pelaku, benda, atau tempat. Pada kalimat pasif, pelaku sering muncul setelah kata by, sedangkan benda yang dikenai tindakan menjadi subjek. Bila dialog memuat banyak nomina, tandai hubungan tiap nomina dengan verba agar tidak tertukar. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Woman: The report was typed by the secretary and signed by the director. Question: Who typed the report?",
        "langkah": [
          "Kalimatnya pasif: report was typed by ...",
          "Pelaku muncul setelah by: the secretary.",
          "Director hanya menandatangani."
        ],
        "jawaban": "The secretary",
        "pembahasan": "Pelaku pengetikan adalah sekretaris, bukan direktur."
      },
      "latihan": [
        {
          "id": "L-SIAPA-APA-DIMANA-1",
          "stimulus": "Man: The final exam was prepared by Professor Lane and checked by her assistant.",
          "stem": "Who prepared the final exam?",
          "opts": [
            "The assistant",
            "Professor Lane",
            "The students",
            "The department head"
          ],
          "ans": 1,
          "exp": "Prepared by Professor Lane menunjukkan pelaku penyiapan ujian."
        },
        {
          "id": "L-SIAPA-APA-DIMANA-2",
          "stimulus": "Woman: I left my keys on the kitchen counter next to the fruit bowl.",
          "stem": "Where are the woman's keys?",
          "opts": [
            "In her bag",
            "On the kitchen counter",
            "Inside the fruit bowl",
            "In the car"
          ],
          "ans": 1,
          "exp": "Kunci diletakkan di meja dapur, di samping mangkuk buah."
        },
        {
          "id": "L-SIAPA-APA-DIMANA-3",
          "stimulus": "Man: The professor gave the students their graded essays in the laboratory after class.",
          "stem": "What did the students receive?",
          "opts": [
            "New textbooks",
            "Laboratory equipment",
            "Their graded essays",
            "A class schedule"
          ],
          "ans": 2,
          "exp": "Benda yang diberikan adalah esai yang sudah dinilai."
        }
      ]
    },
    {
      "id": "L-NEGATIF",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Ungkapan negatif",
      "strategi": "Kenali ungkapan negatif terselubung seperti hardly, rarely, seldom, dan scarcely yang berarti hampir tidak pernah. Negatif ganda seperti not uncommon justru bermakna positif lemah, yaitu cukup umum. Perhatikan pula pola not until yang menunjukkan waktu kejadian sebenarnya terjadi. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Man: Does your brother visit often? Woman: He hardly ever comes home. Question: What does the woman mean?",
        "langkah": [
          "Hardly ever adalah ungkapan hampir negatif.",
          "Artinya hampir tidak pernah.",
          "Pilih parafrase rarely."
        ],
        "jawaban": "Her brother rarely visits",
        "pembahasan": "Hardly ever setara dengan rarely."
      },
      "latihan": [
        {
          "id": "L-NEGATIF-1",
          "stimulus": "Woman: My roommate hardly ever cooks at home.",
          "stem": "What does the woman mean?",
          "opts": [
            "Her roommate cooks every day",
            "Her roommate rarely cooks at home",
            "Her roommate is a good cook",
            "Her roommate never eats at home"
          ],
          "ans": 1,
          "exp": "Hardly ever berarti jarang sekali, bukan tidak pernah sama sekali."
        },
        {
          "id": "L-NEGATIF-2",
          "stimulus": "Man: It is not uncommon for students to work part-time here.",
          "stem": "What does the man mean?",
          "opts": [
            "Students are not allowed to work",
            "Working part-time is fairly common",
            "No student works part-time",
            "Part-time work is unusual"
          ],
          "ans": 1,
          "exp": "Not uncommon adalah negatif ganda yang berarti cukup umum."
        },
        {
          "id": "L-NEGATIF-3",
          "stimulus": "Woman: She didn't submit her assignment until Monday morning.",
          "stem": "When did she submit her assignment?",
          "opts": [
            "On Sunday",
            "On Monday morning",
            "Before the weekend",
            "She never submitted it"
          ],
          "ans": 1,
          "exp": "Pola didn't ... until Monday berarti baru menyerahkan pada Senin pagi."
        }
      ]
    },
    {
      "id": "L-FUNGSI",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Fungsi ungkapan: saran, persetujuan, kejutan",
      "strategi": "Dengarkan maksud pembicara, bukan hanya arti harfiah kata-katanya. Ungkapan seperti why don't we dan how about berfungsi memberi saran, sedangkan pengulangan dengan intonasi naik sering menunjukkan kejutan. Ungkapan I'm not sure menandai ketidakpastian, bukan penolakan. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Woman: Why don't we review the notes tonight? Question: What is the woman doing?",
        "langkah": [
          "Why don't we adalah pola saran.",
          "Ia mengajak belajar malam ini.",
          "Jadi fungsinya memberi saran."
        ],
        "jawaban": "Making a suggestion",
        "pembahasan": "Why don't we ... dipakai untuk menyarankan."
      },
      "latihan": [
        {
          "id": "L-FUNGSI-1",
          "stimulus": "Man: How about meeting at the café after class?",
          "stem": "What is the man doing?",
          "opts": [
            "Asking for directions",
            "Making a suggestion",
            "Refusing an invitation",
            "Apologizing"
          ],
          "ans": 1,
          "exp": "How about ... adalah pola memberi saran atau ajakan."
        },
        {
          "id": "L-FUNGSI-2",
          "stimulus": "Woman: You finished the whole report already? That was fast!",
          "stem": "How does the woman feel?",
          "opts": [
            "Angry",
            "Surprised",
            "Bored",
            "Uncertain"
          ],
          "ans": 1,
          "exp": "Pengulangan already dan komentar that was fast menunjukkan kejutan."
        },
        {
          "id": "L-FUNGSI-3",
          "stimulus": "Man: I'm not sure whether the office is open on Saturdays.",
          "stem": "What does the man express?",
          "opts": [
            "Certainty",
            "Agreement",
            "Uncertainty",
            "Refusal"
          ],
          "ans": 2,
          "exp": "I'm not sure whether menandai ketidakpastian."
        }
      ]
    },
    {
      "id": "L-ANDAIAN",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Harapan dan kondisi tak nyata",
      "strategi": "Pola wish diikuti verba bentuk lampau menunjukkan keadaan yang berlawanan dengan kenyataan sekarang. Kondisi if I were you adalah nasihat, bukan keterangan identitas pembicara. Kondisi lampau dengan pola had dan would have berarti peristiwa itu sebenarnya tidak terjadi. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Man: I wish I had saved more money last year. Question: What does the man mean?",
        "langkah": [
          "Wish + had saved menandai penyesalan lampau.",
          "Kenyataannya ia tidak menabung cukup.",
          "Pilih pernyataan yang berlawanan dengan harapan."
        ],
        "jawaban": "He did not save enough money",
        "pembahasan": "Wish had saved berarti kenyataannya ia tidak cukup menabung."
      },
      "latihan": [
        {
          "id": "L-ANDAIAN-1",
          "stimulus": "Woman: I wish I had studied harder for the quiz.",
          "stem": "What does the woman mean?",
          "opts": [
            "She studied very hard",
            "She did not study hard enough",
            "She will study tomorrow",
            "The quiz was easy"
          ],
          "ans": 1,
          "exp": "Wish had studied menunjukkan penyesalan: ia tidak belajar cukup keras."
        },
        {
          "id": "L-ANDAIAN-2",
          "stimulus": "Man: If I were you, I would talk to the advisor first.",
          "stem": "What is the man doing?",
          "opts": [
            "Giving advice",
            "Describing his job",
            "Refusing to help",
            "Asking a question"
          ],
          "ans": 0,
          "exp": "If I were you adalah pola memberi nasihat."
        },
        {
          "id": "L-ANDAIAN-3",
          "stimulus": "Woman: If the bus had arrived on time, I would not have missed the meeting.",
          "stem": "What happened?",
          "opts": [
            "The bus arrived on time",
            "She attended the meeting",
            "The bus was late and she missed the meeting",
            "The meeting was cancelled"
          ],
          "ans": 2,
          "exp": "Kondisi lampau tak nyata berarti bus terlambat dan ia ketinggalan rapat."
        }
      ]
    },
    {
      "id": "L-IDIOM",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Idiom dan phrasal verb",
      "strategi": "Idiom tidak dapat diterjemahkan kata demi kata, jadi hafalkan maknanya sebagai satu kesatuan. Gunakan konteks kalimat untuk menebak makna phrasal verb yang belum dikenal. Pilihan jawaban yang menerjemahkan idiom secara harfiah hampir selalu merupakan pengecoh. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Man: The meeting was called off because of the storm. Question: What happened to the meeting?",
        "langkah": [
          "Called off adalah phrasal verb.",
          "Konteks badai menunjukkan pembatalan.",
          "Artinya cancelled."
        ],
        "jawaban": "It was cancelled",
        "pembahasan": "Call off berarti membatalkan."
      },
      "latihan": [
        {
          "id": "L-IDIOM-1",
          "stimulus": "Woman: We had to put off the picnic because of the rain.",
          "stem": "What did they do?",
          "opts": [
            "Cancelled the picnic forever",
            "Postponed the picnic",
            "Moved the picnic indoors",
            "Finished the picnic early"
          ],
          "ans": 1,
          "exp": "Put off berarti menunda."
        },
        {
          "id": "L-IDIOM-2",
          "stimulus": "Man: I ran into an old friend at the airport yesterday.",
          "stem": "What happened to the man?",
          "opts": [
            "He collided with his friend",
            "He met his friend unexpectedly",
            "He chased his friend",
            "He called his friend"
          ],
          "ans": 1,
          "exp": "Run into seseorang berarti bertemu tanpa sengaja."
        },
        {
          "id": "L-IDIOM-3",
          "stimulus": "Woman: The first exercise was a piece of cake.",
          "stem": "What does the woman mean?",
          "opts": [
            "The exercise was about food",
            "The exercise was very easy",
            "The exercise was long",
            "The exercise was sweet"
          ],
          "ans": 1,
          "exp": "A piece of cake adalah idiom untuk sesuatu yang sangat mudah."
        }
      ]
    },
    {
      "id": "L-PERCAKAPAN-PANJANG",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Percakapan panjang",
      "strategi": "Pada percakapan panjang, tangkap topik utama dari pertukaran awal dan simpulan dari pertukaran akhir. Catat urutan rencana atau langkah yang disebutkan karena soal urutan sering muncul. Bedakan pendapat tiap pembicara agar tidak menukar siapa menyarankan apa. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Woman: I need to choose between the morning and evening classes. Man: The evening class fits your work schedule better. Woman: You're right, I'll register for that one. Question: What will the woman do?",
        "langkah": [
          "Topiknya memilih kelas.",
          "Saran pria: kelas malam.",
          "Simpulan akhir: ia akan mendaftar kelas malam."
        ],
        "jawaban": "Register for the evening class",
        "pembahasan": "Keputusan akhir perempuan adalah mendaftar kelas malam."
      },
      "latihan": [
        {
          "id": "L-PERCAKAPAN-PANJANG-1",
          "stimulus": "Man: I am thinking of joining the photography club, but it meets during my lab session. Woman: There is also a weekend group that goes on photo walks. Man: That sounds perfect. I will sign up for the weekend group.",
          "stem": "What will the man do?",
          "opts": [
            "Quit his lab session",
            "Join the weekend photography group",
            "Start a new club",
            "Take photography lessons"
          ],
          "ans": 1,
          "exp": "Simpulan akhir: ia akan mendaftar kelompok fotografi akhir pekan."
        },
        {
          "id": "L-PERCAKAPAN-PANJANG-2",
          "stimulus": "Woman: My laptop battery dies after only one hour. Man: Have you tried lowering the screen brightness? Woman: I did, but it did not help. Man: Then the battery probably needs to be replaced.",
          "stem": "What is the main topic of the conversation?",
          "opts": [
            "Buying a new laptop",
            "A problem with a laptop battery",
            "How to adjust a screen",
            "A computer class"
          ],
          "ans": 1,
          "exp": "Seluruh percakapan membahas baterai laptop yang cepat habis."
        },
        {
          "id": "L-PERCAKAPAN-PANJANG-3",
          "stimulus": "Man: To apply for the scholarship, first fill out the online form. Woman: Then what? Man: Upload your transcript, and finally ask a teacher for a recommendation letter.",
          "stem": "What should the woman do first?",
          "opts": [
            "Upload her transcript",
            "Ask for a recommendation letter",
            "Fill out the online form",
            "Visit the scholarship office"
          ],
          "ans": 2,
          "exp": "Urutan pertama yang disebutkan adalah mengisi formulir daring."
        }
      ]
    },
    {
      "id": "L-CERAMAH",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Listening",
      "nama": "Ceramah dan talks",
      "strategi": "Antisipasi topik dari kalimat pembuka ceramah dan dengarkan penanda urutan seperti first, next, dan finally. Soal simpulan menuntut gabungan beberapa detail, bukan satu kalimat saja. Catat contoh yang diberikan pembicara karena soal sering menanyakan fungsi contoh tersebut. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Speaker: Today we will look at how mangrove forests protect coastlines. Their roots slow down waves and shelter young fish. Question: What is the talk mainly about?",
        "langkah": [
          "Kalimat pembuka menyebut topik.",
          "Detail akar dan ikan mendukung topik itu.",
          "Pilih gagasan yang mencakup semuanya."
        ],
        "jawaban": "How mangrove forests protect coastlines",
        "pembahasan": "Topik ceramah dinyatakan pada kalimat pembuka."
      },
      "latihan": [
        {
          "id": "L-CERAMAH-1",
          "stimulus": "Speaker: Mangrove roots slow down ocean waves, trap sediment, and provide shelter for young fish. For these reasons, planting mangroves is one of the cheapest ways to protect a coastline.",
          "stem": "What is the talk mainly about?",
          "opts": [
            "How to catch young fish",
            "The benefits of mangrove forests",
            "The history of coastlines",
            "Types of ocean waves"
          ],
          "ans": 1,
          "exp": "Ceramah menjelaskan manfaat hutan mangrove bagi pesisir."
        },
        {
          "id": "L-CERAMAH-2",
          "stimulus": "Speaker: To borrow a book, first search the catalogue. Next, note the shelf number. Finally, bring the book and your card to the front desk.",
          "stem": "What should students do after finding the shelf number?",
          "opts": [
            "Search the catalogue",
            "Bring the book and card to the front desk",
            "Return the book",
            "Apply for a new card"
          ],
          "ans": 1,
          "exp": "Penanda finally menunjukkan langkah terakhir: membawa buku dan kartu ke meja depan."
        },
        {
          "id": "L-CERAMAH-3",
          "stimulus": "Speaker: Bees communicate the location of flowers through a waggle dance. The angle of the dance shows direction, and its duration shows distance.",
          "stem": "What can be inferred from the talk?",
          "opts": [
            "Bees cannot find flowers alone",
            "The dance gives information about where flowers are",
            "Bees dance only in the morning",
            "Flowers attract bees by sound"
          ],
          "ans": 1,
          "exp": "Arah dan jarak bunga disampaikan lewat tarian lebah."
        }
      ]
    },
    {
      "id": "S-KLAUSA-TUNGGAL",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Klausa tunggal: subjek dan verba",
      "strategi": "Setiap klausa membutuhkan subjek dan verba yang sepakat dalam jumlah. Abaikan frasa preposisi di antara subjek dan verba saat menentukan bentuk verba. Kata seperti each, everyone, dan neither diperlakukan sebagai tunggal.",
      "contoh": {
        "soal": "The box of old photographs ___ on the shelf. (A) are (B) is (C) were (D) have been",
        "langkah": [
          "Subjeknya the box, tunggal.",
          "Frasa of old photographs hanya keterangan.",
          "Verba tunggal masa kini: is."
        ],
        "jawaban": "(B) is",
        "pembahasan": "Subjek tunggal box memakai is."
      },
      "latihan": [
        {
          "id": "S-KLAUSA-TUNGGAL-1",
          "stimulus": "",
          "stem": "The list of student names ___ on the teacher's desk.",
          "opts": [
            "are",
            "is",
            "were",
            "have been"
          ],
          "ans": 1,
          "exp": "Subjek list tunggal, sehingga verbanya is; frasa of student names diabaikan."
        },
        {
          "id": "S-KLAUSA-TUNGGAL-2",
          "stimulus": "",
          "stem": "Each of the participants ___ a certificate at the end of the workshop.",
          "opts": [
            "receive",
            "receives",
            "have received",
            "are receiving"
          ],
          "ans": 1,
          "exp": "Each bersifat tunggal sehingga memakai receives."
        },
        {
          "id": "S-KLAUSA-TUNGGAL-3",
          "stimulus": "",
          "stem": "Identify the error: Neither of the answers (A) are (B) correct, so the teacher (C) explained the problem (D) again.",
          "opts": [
            "(A) are",
            "(B) correct",
            "(C) explained",
            "(D) again"
          ],
          "ans": 0,
          "exp": "Neither bersifat tunggal; seharusnya is, bukan are."
        }
      ]
    },
    {
      "id": "S-KLAUSA-GANDA",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Klausa ganda dan konektor",
      "strategi": "Dua klausa harus dihubungkan konektor yang sesuai hubungan maknanya, misalnya although untuk pertentangan dan because untuk sebab. Klausa adjektiva diawali who, which, atau that dan menerangkan nomina sebelumnya. Klausa nomina dapat menjadi subjek atau objek dan diawali kata seperti what, whether, atau that.",
      "contoh": {
        "soal": "___ it was raining, the match continued. (A) Because (B) Although (C) Unless (D) So that",
        "langkah": [
          "Hujan dan pertandingan lanjut adalah pertentangan.",
          "Konektor pertentangan: although.",
          "Because menunjukkan sebab, tidak cocok."
        ],
        "jawaban": "(B) Although",
        "pembahasan": "Although menandai pertentangan antara hujan dan pertandingan yang berlanjut."
      },
      "latihan": [
        {
          "id": "S-KLAUSA-GANDA-1",
          "stimulus": "",
          "stem": "___ the road was slippery, the driver continued the journey carefully.",
          "opts": [
            "Because",
            "Although",
            "Unless",
            "So that"
          ],
          "ans": 1,
          "exp": "Jalan licin tetapi perjalanan berlanjut adalah pertentangan, memakai although."
        },
        {
          "id": "S-KLAUSA-GANDA-2",
          "stimulus": "",
          "stem": "The novel ___ she borrowed from the library is very interesting.",
          "opts": [
            "who",
            "whom",
            "that",
            "whose"
          ],
          "ans": 2,
          "exp": "Klausa adjektiva menerangkan novel (benda) memakai that."
        },
        {
          "id": "S-KLAUSA-GANDA-3",
          "stimulus": "",
          "stem": "___ he said during the meeting surprised everyone.",
          "opts": [
            "What",
            "Which book",
            "Whose",
            "When book"
          ],
          "ans": 0,
          "exp": "Klausa nomina sebagai subjek diawali what: apa yang ia katakan."
        }
      ]
    },
    {
      "id": "S-BENTUK-KATA",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Bentuk dan kelas kata",
      "strategi": "Tentukan kelas kata yang dibutuhkan posisi kosong: nomina setelah artikel, adjektiva sebelum nomina, adverbia menerangkan verba. Perhatikan akhiran khas seperti -tion untuk nomina dan -ly untuk adverbia. Untuk perbandingan dua hal gunakan bentuk komparatif, dan untuk yang paling gunakan superlatif.",
      "contoh": {
        "soal": "The committee made a ___ yesterday. (A) decide (B) decision (C) decisive (D) decisively",
        "langkah": [
          "Setelah a dibutuhkan nomina.",
          "Decision adalah nomina.",
          "Decide verba, decisive adjektiva, decisively adverbia."
        ],
        "jawaban": "(B) decision",
        "pembahasan": "Posisi setelah artikel a membutuhkan nomina decision."
      },
      "latihan": [
        {
          "id": "S-BENTUK-KATA-1",
          "stimulus": "",
          "stem": "The manager announced an important ___ this morning.",
          "opts": [
            "decide",
            "decision",
            "decisive",
            "decisively"
          ],
          "ans": 1,
          "exp": "Setelah an important dibutuhkan nomina: decision."
        },
        {
          "id": "S-BENTUK-KATA-2",
          "stimulus": "",
          "stem": "This route is ___ than the one we took yesterday.",
          "opts": [
            "short",
            "shorter",
            "shortest",
            "shortly"
          ],
          "ans": 1,
          "exp": "Perbandingan dua rute dengan than memakai komparatif shorter."
        },
        {
          "id": "S-BENTUK-KATA-3",
          "stimulus": "",
          "stem": "She answered the questions very ___.",
          "opts": [
            "quick",
            "quickness",
            "quickly",
            "quicken"
          ],
          "ans": 2,
          "exp": "Menerangkan verba answered dibutuhkan adverbia quickly."
        }
      ]
    },
    {
      "id": "S-VERBA",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Verba: tense, modal, pasif, gerund",
      "strategi": "Sesuaikan tense dengan penanda waktu dalam kalimat, misalnya yesterday untuk lampau dan since untuk perfect. Bentuk pasif memakai be ditambah past participle dan dipakai bila subjek dikenai tindakan. Setelah verba tertentu seperti enjoy dan avoid, gunakan gerund berakhiran -ing.",
      "contoh": {
        "soal": "The bridge ___ in 1990. (A) built (B) was built (C) builds (D) building",
        "langkah": [
          "Jembatan dikenai tindakan membangun, jadi pasif.",
          "Penanda 1990 menunjukkan lampau.",
          "Pasif lampau: was built."
        ],
        "jawaban": "(B) was built",
        "pembahasan": "Subjek pasif dan waktu lampau menuntut was built."
      },
      "latihan": [
        {
          "id": "S-VERBA-1",
          "stimulus": "",
          "stem": "The new library ___ last year by the city government.",
          "opts": [
            "built",
            "was built",
            "builds",
            "building"
          ],
          "ans": 1,
          "exp": "Perpustakaan dibangun (pasif) tahun lalu: was built."
        },
        {
          "id": "S-VERBA-2",
          "stimulus": "",
          "stem": "He enjoys ___ to traditional music in the evening.",
          "opts": [
            "listen",
            "listens",
            "listening",
            "listened"
          ],
          "ans": 2,
          "exp": "Setelah enjoy digunakan gerund: listening."
        },
        {
          "id": "S-VERBA-3",
          "stimulus": "",
          "stem": "The lights are off, so they ___ have already left the office.",
          "opts": [
            "must",
            "can to",
            "should to",
            "ought"
          ],
          "ans": 0,
          "exp": "Modal must have + past participle menyatakan simpulan kuat tentang masa lampau."
        }
      ]
    },
    {
      "id": "S-STRUKTUR-KHUSUS",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Struktur khusus: inversi dan paralelisme",
      "strategi": "Setelah ungkapan negatif di awal kalimat seperti never dan seldom, urutan subjek dan verba bantu dibalik. Unsur-unsur dalam daftar harus sejajar bentuknya, misalnya semua gerund atau semua nomina. Aposisi adalah frasa nomina yang menerangkan nomina sebelumnya dan diapit koma.",
      "contoh": {
        "soal": "Never ___ such a beautiful sunset. (A) I have seen (B) have I seen (C) I saw have (D) seen I have",
        "langkah": [
          "Never di awal memicu inversi.",
          "Verba bantu have mendahului subjek I.",
          "Bentuknya have I seen."
        ],
        "jawaban": "(B) have I seen",
        "pembahasan": "Inversi setelah never: have I seen."
      },
      "latihan": [
        {
          "id": "S-STRUKTUR-KHUSUS-1",
          "stimulus": "",
          "stem": "Seldom ___ such a crowded market.",
          "opts": [
            "we have seen",
            "have we seen",
            "we saw have",
            "seen we have"
          ],
          "ans": 1,
          "exp": "Seldom di awal kalimat memicu inversi: have we seen."
        },
        {
          "id": "S-STRUKTUR-KHUSUS-2",
          "stimulus": "",
          "stem": "The course teaches reading, writing, and ___.",
          "opts": [
            "to speak",
            "speaking",
            "speak",
            "spoke"
          ],
          "ans": 1,
          "exp": "Paralelisme daftar gerund: reading, writing, and speaking."
        },
        {
          "id": "S-STRUKTUR-KHUSUS-3",
          "stimulus": "",
          "stem": "Dr. Sari, ___ at the university, will lead the seminar.",
          "opts": [
            "a botanist",
            "botany",
            "botanical",
            "botanists are"
          ],
          "ans": 0,
          "exp": "Aposisi berupa frasa nomina tunggal a botanist menerangkan Dr. Sari."
        }
      ]
    },
    {
      "id": "S-KATA-FUNGSI",
      "program": [
        "itp"
      ],
      "section": "Structure & Written Expression",
      "nama": "Kata fungsi: preposisi, artikel, quantifier",
      "strategi": "Banyak adjektiva dan verba berpasangan tetap dengan preposisi tertentu, misalnya interested in dan depend on. Artikel a atau an ditentukan bunyi awal kata berikutnya, bukan hurufnya saja. Quantifier few untuk nomina jamak terhitung dan little untuk nomina tak terhitung.",
      "contoh": {
        "soal": "She is interested ___ marine biology. (A) on (B) in (C) at (D) for",
        "langkah": [
          "Pasangan tetap interested adalah in.",
          "Preposisi lain tidak lazim.",
          "Jawabannya in."
        ],
        "jawaban": "(B) in",
        "pembahasan": "Interested selalu berpasangan dengan in."
      },
      "latihan": [
        {
          "id": "S-KATA-FUNGSI-1",
          "stimulus": "",
          "stem": "He is very interested ___ traditional architecture.",
          "opts": [
            "on",
            "in",
            "at",
            "for"
          ],
          "ans": 1,
          "exp": "Interested in adalah pasangan tetap."
        },
        {
          "id": "S-KATA-FUNGSI-2",
          "stimulus": "",
          "stem": "She studies at ___ university in the capital city.",
          "opts": [
            "a",
            "an",
            "the book",
            "some"
          ],
          "ans": 0,
          "exp": "University diawali bunyi konsonan yu, sehingga memakai a."
        },
        {
          "id": "S-KATA-FUNGSI-3",
          "stimulus": "",
          "stem": "Only ___ students attended the optional tutorial.",
          "opts": [
            "much",
            "little",
            "few",
            "a little"
          ],
          "ans": 2,
          "exp": "Students adalah nomina jamak terhitung, memakai few."
        }
      ]
    },
    {
      "id": "R-KOSAKATA",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Kosakata dalam konteks",
      "strategi": "Makna kata sulit dapat ditebak dari kalimat di sekitarnya, terutama contoh, lawan kata, dan penjelasan ulang. Ganti kata target dengan tiap pilihan dan periksa apakah kalimat tetap masuk akal. Hindari memilih makna kamus pertama bila konteks menunjukkan makna lain.",
      "contoh": {
        "soal": "Passage: Water is scarce in the desert, so travelers must carry enough for the whole journey. Question: Scarce is closest in meaning to ...",
        "langkah": [
          "Konteks gurun dan harus membawa air menunjukkan kelangkaan.",
          "Scarce berarti langka atau sedikit.",
          "Pilih limited in supply."
        ],
        "jawaban": "Limited in supply",
        "pembahasan": "Scarce berarti tersedia dalam jumlah sedikit."
      },
      "latihan": [
        {
          "id": "R-KOSAKATA-1",
          "stimulus": "Clean water is scarce in the village during the dry season, so families store rainwater in large tanks.",
          "stem": "The word scarce is closest in meaning to",
          "opts": [
            "plentiful",
            "limited in supply",
            "expensive",
            "polluted"
          ],
          "ans": 1,
          "exp": "Konteks musim kemarau dan menyimpan air hujan menunjukkan air terbatas."
        },
        {
          "id": "R-KOSAKATA-2",
          "stimulus": "The ancient temple, built more than a thousand years ago, still attracts many visitors.",
          "stem": "The word ancient is closest in meaning to",
          "opts": [
            "very old",
            "very large",
            "recently built",
            "well known"
          ],
          "ans": 0,
          "exp": "Dibangun lebih dari seribu tahun lalu menunjukkan ancient berarti sangat tua."
        },
        {
          "id": "R-KOSAKATA-3",
          "stimulus": "Sales declined sharply after the price increase, falling by almost half in one month.",
          "stem": "The word declined is closest in meaning to",
          "opts": [
            "increased",
            "decreased",
            "remained stable",
            "recovered"
          ],
          "ans": 1,
          "exp": "Falling by almost half menjelaskan declined berarti menurun."
        }
      ]
    },
    {
      "id": "R-REFERENSI",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Referensi kata ganti",
      "strategi": "Kata ganti seperti it, they, dan this merujuk pada nomina yang disebutkan sebelumnya. Ganti kata ganti itu dengan kandidat rujukannya dan uji apakah kalimat tetap logis. Rujukan biasanya nomina terdekat yang sesuai jumlah dan maknanya.",
      "contoh": {
        "soal": "Passage: The engineers tested the new bridge. It can support twice the weight of the old one. Question: It refers to ...",
        "langkah": [
          "It adalah subjek kalimat kedua.",
          "Kandidat sebelumnya: the new bridge.",
          "Jembatan yang dapat menahan beban."
        ],
        "jawaban": "The new bridge",
        "pembahasan": "It merujuk pada jembatan baru."
      },
      "latihan": [
        {
          "id": "R-REFERENSI-1",
          "stimulus": "The farmers planted rice in the wet fields. They harvest it after about four months.",
          "stem": "The word they refers to",
          "opts": [
            "the wet fields",
            "the farmers",
            "the rice",
            "four months"
          ],
          "ans": 1,
          "exp": "Yang memanen adalah para petani."
        },
        {
          "id": "R-REFERENSI-2",
          "stimulus": "The museum opened a new exhibition last week. It displays photographs from the 1950s.",
          "stem": "The word it refers to",
          "opts": [
            "the museum",
            "last week",
            "the new exhibition",
            "the photographs"
          ],
          "ans": 2,
          "exp": "Yang menampilkan foto adalah pameran baru."
        },
        {
          "id": "R-REFERENSI-3",
          "stimulus": "Regular exercise improves sleep and reduces stress. This is why doctors recommend it to their patients.",
          "stem": "The word this refers to",
          "opts": [
            "stress",
            "the benefit of regular exercise",
            "the doctors",
            "the patients"
          ],
          "ans": 1,
          "exp": "This merujuk pada manfaat olahraga teratur yang disebutkan sebelumnya."
        }
      ]
    },
    {
      "id": "R-DETAIL",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Detail faktual",
      "strategi": "Soal detail menanyakan informasi yang dinyatakan langsung dalam teks, jadi temukan kalimat sumbernya sebelum menjawab. Pada soal negatif seperti NOT mentioned, periksa tiap pilihan satu per satu terhadap teks. Pilihan yang benar sering merupakan parafrase, bukan salinan persis kalimat teks.",
      "contoh": {
        "soal": "Passage: The course meets twice a week, on Tuesday and Friday evenings. Question: How often does the course meet?",
        "langkah": [
          "Cari kalimat tentang jadwal kursus.",
          "Teks menyebut twice a week.",
          "Jawabannya dua kali seminggu."
        ],
        "jawaban": "Twice a week",
        "pembahasan": "Teks menyatakan kursus bertemu dua kali seminggu."
      },
      "latihan": [
        {
          "id": "R-DETAIL-1",
          "stimulus": "The workshop runs for three days, from Monday to Wednesday, and each session lasts two hours.",
          "stem": "How long does each workshop session last?",
          "opts": [
            "One hour",
            "Two hours",
            "Three hours",
            "Three days"
          ],
          "ans": 1,
          "exp": "Teks menyatakan tiap sesi berlangsung dua jam."
        },
        {
          "id": "R-DETAIL-2",
          "stimulus": "The library offers free internet access, study rooms, and printing services for students.",
          "stem": "Which of the following is NOT mentioned as a library service?",
          "opts": [
            "Internet access",
            "Study rooms",
            "Printing services",
            "Book delivery to homes"
          ],
          "ans": 3,
          "exp": "Pengantaran buku ke rumah tidak disebutkan dalam teks."
        },
        {
          "id": "R-DETAIL-3",
          "stimulus": "Mount Bromo is located in East Java and is famous for its sunrise views over a sea of sand.",
          "stem": "According to the passage, Mount Bromo is famous for",
          "opts": [
            "its tall waterfalls",
            "its sunrise views",
            "its dense forests",
            "its hot springs"
          ],
          "ans": 1,
          "exp": "Teks menyebut pemandangan matahari terbitnya yang terkenal."
        }
      ]
    },
    {
      "id": "R-INFERENSI",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Inferensi",
      "strategi": "Inferensi adalah simpulan yang didukung fakta tersurat, bukan tebakan bebas. Gabungkan dua atau lebih petunjuk dalam teks sebelum memilih jawaban. Tolak pilihan yang terlalu mutlak dengan kata always atau never bila teks tidak menyatakannya.",
      "contoh": {
        "soal": "Passage: Sinta brought an umbrella and wore a raincoat before leaving. Question: It can be inferred that ...",
        "langkah": [
          "Payung dan jas hujan adalah petunjuk cuaca.",
          "Ia mengantisipasi hujan.",
          "Simpulan: ia memperkirakan akan hujan."
        ],
        "jawaban": "She expected rain",
        "pembahasan": "Membawa payung dan jas hujan menunjukkan ia mengantisipasi hujan."
      },
      "latihan": [
        {
          "id": "R-INFERENSI-1",
          "stimulus": "The shop lowered its prices and stayed open until midnight during the holiday week.",
          "stem": "It can be inferred that the shop wanted to",
          "opts": [
            "attract more customers",
            "close earlier",
            "hire new workers",
            "move to a new location"
          ],
          "ans": 0,
          "exp": "Menurunkan harga dan buka lebih lama menunjukkan usaha menarik pelanggan."
        },
        {
          "id": "R-INFERENSI-2",
          "stimulus": "After months of practice, Dimas could finally play the song without looking at the notes.",
          "stem": "It can be inferred that Dimas",
          "opts": [
            "never practiced",
            "had memorized the song",
            "disliked the song",
            "wrote the song himself"
          ],
          "ans": 1,
          "exp": "Bermain tanpa melihat not menunjukkan ia telah menghafal lagu itu."
        },
        {
          "id": "R-INFERENSI-3",
          "stimulus": "The tickets sold out within an hour, and many people were turned away at the door.",
          "stem": "It can be inferred that the event was",
          "opts": [
            "cancelled",
            "very popular",
            "free of charge",
            "held outdoors"
          ],
          "ans": 1,
          "exp": "Tiket habis dalam sejam menunjukkan acara sangat diminati."
        }
      ]
    },
    {
      "id": "R-GAGASAN-UTAMA",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Gagasan utama",
      "strategi": "Gagasan utama mencakup seluruh paragraf, bukan hanya satu detail pendukung. Kalimat pertama dan terakhir paragraf sering memuat petunjuk topik. Tolak pilihan yang terlalu sempit karena hanya menyebut contoh, dan yang terlalu luas karena melampaui teks.",
      "contoh": {
        "soal": "Passage: Regular reading builds vocabulary, improves concentration, and broadens knowledge. For these reasons, teachers encourage students to read every day. Question: The main idea is ...",
        "langkah": [
          "Detailnya: kosakata, konsentrasi, pengetahuan.",
          "Semuanya manfaat membaca teratur.",
          "Gagasan utama mencakup ketiganya."
        ],
        "jawaban": "Regular reading has many benefits",
        "pembahasan": "Seluruh paragraf membahas manfaat membaca teratur."
      },
      "latihan": [
        {
          "id": "R-GAGASAN-UTAMA-1",
          "stimulus": "Cycling to work saves money on fuel, reduces air pollution, and improves physical fitness. Many cities therefore build special lanes for bicycles.",
          "stem": "What is the main idea of the passage?",
          "opts": [
            "Bicycles are expensive",
            "Cycling to work has several benefits",
            "Cities need more roads",
            "Fuel prices are rising"
          ],
          "ans": 1,
          "exp": "Paragraf menyebut beberapa manfaat bersepeda ke tempat kerja."
        },
        {
          "id": "R-GAGASAN-UTAMA-2",
          "stimulus": "The city park contains a lake, jogging tracks, and a small library. Families gather there every weekend for picnics and games.",
          "stem": "What is the passage mainly about?",
          "opts": [
            "How to build a lake",
            "A city park and its facilities",
            "Weekend games for children",
            "The history of libraries"
          ],
          "ans": 1,
          "exp": "Paragraf menggambarkan taman kota dan fasilitasnya."
        },
        {
          "id": "R-GAGASAN-UTAMA-3",
          "stimulus": "Learning a second language helps people communicate while traveling, understand other cultures, and find better jobs.",
          "stem": "What is the main idea of the passage?",
          "opts": [
            "Traveling is expensive",
            "Learning a second language is useful",
            "Jobs are hard to find",
            "Cultures are very different"
          ],
          "ans": 1,
          "exp": "Semua detail menunjukkan kegunaan mempelajari bahasa kedua."
        }
      ]
    },
    {
      "id": "R-ORGANISASI",
      "program": [
        "itp",
        "ibt"
      ],
      "section": "Reading",
      "nama": "Organisasi dan tujuan retoris",
      "strategi": "Perhatikan bagaimana paragraf disusun: sebab-akibat, perbandingan, urutan waktu, atau masalah-solusi. Soal tujuan menanyakan mengapa penulis menyebut suatu contoh atau detail. Ringkasan terbaik memuat gagasan utama dan poin pendukung terpenting tanpa detail kecil.",
      "contoh": {
        "soal": "Passage: For example, the village built a small dam to store rainwater for the dry season. Question: Why does the author mention the dam?",
        "langkah": [
          "Penanda for example menunjukkan contoh.",
          "Contoh itu mendukung gagasan penyimpanan air.",
          "Jadi fungsinya memberi contoh nyata."
        ],
        "jawaban": "To give an example of storing rainwater",
        "pembahasan": "Bendungan kecil disebut sebagai contoh penyimpanan air hujan."
      },
      "latihan": [
        {
          "id": "R-ORGANISASI-1",
          "stimulus": "Many coastal villages face flooding during the rainy season. To solve this problem, residents plant mangrove trees along the shore.",
          "stem": "How is the passage organized?",
          "opts": [
            "Comparison and contrast",
            "Problem and solution",
            "Chronological order",
            "Cause and definition"
          ],
          "ans": 1,
          "exp": "Paragraf menyebut masalah banjir lalu solusinya menanam mangrove."
        },
        {
          "id": "R-ORGANISASI-2",
          "stimulus": "Unlike the north coast, which is flat and sandy, the south coast is rocky and steep.",
          "stem": "Why does the author mention the north coast?",
          "opts": [
            "To contrast it with the south coast",
            "To describe its history",
            "To explain flooding",
            "To give directions"
          ],
          "ans": 0,
          "exp": "Unlike menandai perbandingan kontras antara kedua pantai."
        },
        {
          "id": "R-ORGANISASI-3",
          "stimulus": "Trees clean the air, provide shade, and prevent soil erosion. Planting more trees in cities therefore improves both health and the environment.",
          "stem": "Which sentence best summarizes the passage?",
          "opts": [
            "Cities have many buildings",
            "Planting trees in cities brings health and environmental benefits",
            "Soil erosion is dangerous",
            "Shade is pleasant in summer"
          ],
          "ans": 1,
          "exp": "Ringkasan terbaik mencakup gagasan utama dan manfaat pendukungnya."
        }
      ]
    },
    {
      "id": "R-KATA",
      "program": [
        "ibt"
      ],
      "section": "Reading",
      "nama": "Complete the words",
      "strategi": "Lengkapi kata yang terpotong dengan membaca makna kalimat secara utuh terlebih dahulu. Perhatikan huruf awal yang sudah diberikan dan kelas kata yang dibutuhkan posisi tersebut. Periksa ejaan pilihan secara cermat karena pengecoh sering hanya berbeda satu huruf. Latihan pilihan ganda ini adalah persiapan untuk mengenali pola tugasnya, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Sentence: The library will ext___ its opening hours during exams. Choices: extend, extent, external, extra",
        "langkah": [
          "Makna kalimat: perpustakaan akan memperpanjang jam buka.",
          "Kata yang dibutuhkan verba.",
          "Extend adalah verba yang tepat."
        ],
        "jawaban": "extend",
        "pembahasan": "Extend berarti memperpanjang dan cocok sebagai verba."
      },
      "latihan": [
        {
          "id": "R-KATA-1",
          "stimulus": "Students must sub___ their assignments before Friday.",
          "stem": "Choose the word that best completes the sentence.",
          "opts": [
            "submit",
            "subject",
            "subway",
            "subtle"
          ],
          "ans": 0,
          "exp": "Submit assignments berarti menyerahkan tugas."
        },
        {
          "id": "R-KATA-2",
          "stimulus": "The new policy will imp___ the quality of public services.",
          "stem": "Choose the word that best completes the sentence.",
          "opts": [
            "imply",
            "improve",
            "import",
            "impose"
          ],
          "ans": 1,
          "exp": "Improve the quality berarti meningkatkan kualitas."
        },
        {
          "id": "R-KATA-3",
          "stimulus": "Regular exercise is ess___ for maintaining good health.",
          "stem": "Choose the word that best completes the sentence.",
          "opts": [
            "essential",
            "essay",
            "estimate",
            "escape"
          ],
          "ans": 0,
          "exp": "Essential for berarti sangat penting untuk."
        }
      ]
    },
    {
      "id": "R-HARIAN",
      "program": [
        "ibt"
      ],
      "section": "Reading",
      "nama": "Teks kehidupan sehari-hari",
      "strategi": "Teks harian seperti pengumuman, email, dan jadwal dibaca dengan memindai informasi kunci: siapa, kapan, dan apa yang harus dilakukan. Perhatikan tanggal, jam, dan syarat yang sering menjadi inti pertanyaan. Abaikan detail yang tidak ditanyakan agar waktu tetap hemat. Latihan pilihan ganda ini adalah persiapan untuk mengenali pola tugasnya, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Notice: The gym will close early at 6 p.m. on Sunday for cleaning. Question: Why will the gym close early?",
        "langkah": [
          "Pindai pengumuman mencari alasan.",
          "Frasa for cleaning adalah alasannya.",
          "Jawabannya untuk pembersihan."
        ],
        "jawaban": "For cleaning",
        "pembahasan": "Pengumuman menyebut penutupan awal untuk pembersihan."
      },
      "latihan": [
        {
          "id": "R-HARIAN-1",
          "stimulus": "Notice: The campus clinic will be closed on Saturday for maintenance. It will reopen on Monday at 8 a.m.",
          "stem": "When will the clinic reopen?",
          "opts": [
            "Saturday morning",
            "Sunday at 8 a.m.",
            "Monday at 8 a.m.",
            "Monday evening"
          ],
          "ans": 2,
          "exp": "Pengumuman menyatakan klinik buka kembali Senin pukul 08.00."
        },
        {
          "id": "R-HARIAN-2",
          "stimulus": "Email: Dear students, please bring your identification card to the exam. Calculators are not allowed.",
          "stem": "What must students bring to the exam?",
          "opts": [
            "A calculator",
            "Their identification card",
            "A dictionary",
            "Their textbook"
          ],
          "ans": 1,
          "exp": "Email meminta siswa membawa kartu identitas."
        },
        {
          "id": "R-HARIAN-3",
          "stimulus": "Schedule: Bus A departs at 07.00, Bus B at 07.45, and Bus C at 08.30 from the main gate.",
          "stem": "Which bus departs first?",
          "opts": [
            "Bus A",
            "Bus B",
            "Bus C",
            "All depart together"
          ],
          "ans": 0,
          "exp": "Bus A berangkat paling awal pukul 07.00."
        }
      ]
    },
    {
      "id": "L-RESPONS",
      "program": [
        "ibt"
      ],
      "section": "Listening",
      "nama": "Choose a response",
      "strategi": "Dengarkan ucapan pembicara lalu pilih respons yang paling wajar secara sosial dan gramatikal. Respons harus menjawab maksud ucapan, misalnya tawaran dijawab penerimaan atau penolakan sopan. Tolak pilihan yang topiknya tidak nyambung walau kata-katanya mirip. Latihan pilihan ganda ini adalah persiapan untuk mengenali pola tugasnya, sedangkan tugas penuhnya dikerjakan pada simulasi iBT. Pada platform ini stimulus ditampilkan sebagai transkrip tertulis, tetapi latihlah seolah mendengar: baca sekali dengan tempo wajar, tangkap kata kunci, lalu jawab tanpa membaca ulang seluruh teks.",
      "contoh": {
        "soal": "Speaker: Would you like some help with those boxes? Best response: ...",
        "langkah": [
          "Ucapan itu adalah tawaran bantuan.",
          "Respons wajar: menerima dengan terima kasih.",
          "Pilih Yes, please. That would be great."
        ],
        "jawaban": "Yes, please. That would be great.",
        "pembahasan": "Tawaran bantuan dijawab penerimaan sopan."
      },
      "latihan": [
        {
          "id": "L-RESPONS-1",
          "stimulus": "Speaker: Excuse me, could you tell me where the post office is?",
          "stem": "Choose the best response.",
          "opts": [
            "Sure, it is next to the bank.",
            "I posted the letter yesterday.",
            "The office opens at nine.",
            "Yes, I like post offices."
          ],
          "ans": 0,
          "exp": "Pertanyaan arah dijawab dengan petunjuk lokasi."
        },
        {
          "id": "L-RESPONS-2",
          "stimulus": "Speaker: I am sorry I missed your presentation yesterday.",
          "stem": "Choose the best response.",
          "opts": [
            "That is all right. I can share the slides with you.",
            "The presentation was in Room 204.",
            "Yes, I presented yesterday.",
            "No, I did not miss it."
          ],
          "ans": 0,
          "exp": "Permintaan maaf dijawab dengan penerimaan yang wajar."
        },
        {
          "id": "L-RESPONS-3",
          "stimulus": "Speaker: Would you like to join us for lunch?",
          "stem": "Choose the best response.",
          "opts": [
            "Lunch is at noon.",
            "I would love to, thank you.",
            "The cafeteria is crowded.",
            "Yes, I ate lunch."
          ],
          "ans": 1,
          "exp": "Ajakan makan siang dijawab penerimaan sopan."
        }
      ]
    },
    {
      "id": "SP-ULANG",
      "program": [
        "ibt"
      ],
      "section": "Speaking",
      "nama": "Listen and repeat",
      "strategi": "Tugas ini melatih ketepatan menangkap dan mengulang kalimat persis seperti yang didengar. Fokuskan pada urutan kata, akhiran verba, dan kata fungsi kecil yang mudah hilang. Latihan pilihan ganda ini adalah persiapan untuk mengenali kalimat yang sama persis, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Heard: The museum opens at nine in the morning. Choices differ in one word each.",
        "langkah": [
          "Tangkap kata kunci: museum, opens, nine, morning.",
          "Bandingkan tiap pilihan kata demi kata.",
          "Pilih yang identik."
        ],
        "jawaban": "The museum opens at nine in the morning.",
        "pembahasan": "Pilihan yang identik dengan kalimat yang didengar adalah jawaban benar."
      },
      "latihan": [
        {
          "id": "SP-ULANG-1",
          "stimulus": "Heard: Please return the book to the front desk.",
          "stem": "Choose the sentence that repeats the heard sentence exactly.",
          "opts": [
            "Please return the book to the front desk.",
            "Please return the books to the front desk.",
            "Please return the book to the back desk.",
            "Please bring the book to the front desk."
          ],
          "ans": 0,
          "exp": "Hanya pilihan pertama yang identik kata demi kata."
        },
        {
          "id": "SP-ULANG-2",
          "stimulus": "Heard: The class will begin in ten minutes.",
          "stem": "Choose the sentence that repeats the heard sentence exactly.",
          "opts": [
            "The class will begin in ten minute.",
            "The class would begin in ten minutes.",
            "The class will begin in ten minutes.",
            "The classes will begin in ten minutes."
          ],
          "ans": 2,
          "exp": "Perhatikan will dan minutes yang jamak."
        },
        {
          "id": "SP-ULANG-3",
          "stimulus": "Heard: She has lived in this city since 2015.",
          "stem": "Choose the sentence that repeats the heard sentence exactly.",
          "opts": [
            "She has lived in this city for 2015.",
            "She had lived in this city since 2015.",
            "She has lived in this city since 2015.",
            "She has live in this city since 2015."
          ],
          "ans": 2,
          "exp": "Bentuk has lived dan since 2015 harus dipertahankan persis."
        }
      ]
    },
    {
      "id": "SP-WAWANCARA",
      "program": [
        "ibt"
      ],
      "section": "Speaking",
      "nama": "Interview",
      "strategi": "Jawaban wawancara yang baik menjawab pertanyaan langsung lalu menambah alasan atau contoh singkat. Hindari jawaban satu kata karena tugas ini menilai pengembangan gagasan. Latihan pilihan ganda ini adalah persiapan untuk mengenali respons terbaik, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Question: Do you prefer studying alone or with friends? Best response develops a preference with a reason.",
        "langkah": [
          "Jawab pilihan secara langsung.",
          "Tambahkan alasan.",
          "Beri contoh singkat bila perlu."
        ],
        "jawaban": "I prefer studying alone because I can concentrate better, although I review with friends before exams.",
        "pembahasan": "Respons terbaik menyatakan pilihan, alasan, dan nuansa tambahan."
      },
      "latihan": [
        {
          "id": "SP-WAWANCARA-1",
          "stimulus": "Interviewer: What is your favorite subject at school, and why?",
          "stem": "Choose the best response.",
          "opts": [
            "Biology.",
            "My favorite subject is biology because I enjoy learning how living things work, especially during laboratory activities.",
            "Subjects are important.",
            "I go to school every day."
          ],
          "ans": 1,
          "exp": "Respons terbaik menjawab pertanyaan dan memberi alasan serta contoh."
        },
        {
          "id": "SP-WAWANCARA-2",
          "stimulus": "Interviewer: How do you usually spend your weekends?",
          "stem": "Choose the best response.",
          "opts": [
            "Weekends are two days.",
            "I usually help my parents in the garden in the morning and read novels in the afternoon, which helps me relax.",
            "Saturday and Sunday.",
            "I spend money."
          ],
          "ans": 1,
          "exp": "Jawaban dikembangkan dengan kegiatan dan alasan."
        },
        {
          "id": "SP-WAWANCARA-3",
          "stimulus": "Interviewer: Would you like to study abroad in the future?",
          "stem": "Choose the best response.",
          "opts": [
            "Abroad is far.",
            "Yes, I would like to study abroad because I want to experience a different culture and improve my English.",
            "The future is coming.",
            "Study is good."
          ],
          "ans": 1,
          "exp": "Jawaban langsung disertai dua alasan yang jelas."
        }
      ]
    },
    {
      "id": "W-SUSUN",
      "program": [
        "ibt"
      ],
      "section": "Writing",
      "nama": "Build a sentence",
      "strategi": "Susun kalimat dengan mengenali subjek dan verba utama terlebih dahulu, lalu letakkan keterangan pada posisi yang wajar. Perhatikan pasangan tetap seperti interested in dan depend on. Latihan pilihan ganda ini adalah persiapan untuk mengenali susunan terbaik, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Words: interested / she / in / is / photography. Best sentence: She is interested in photography.",
        "langkah": [
          "Subjek she, verba is.",
          "Pasangan tetap interested in.",
          "Objek photography di akhir."
        ],
        "jawaban": "She is interested in photography.",
        "pembahasan": "Susunan subjek-verba-adjektiva-preposisi-objek adalah yang benar."
      },
      "latihan": [
        {
          "id": "W-SUSUN-1",
          "stimulus": "Words: library / the / opens / at / eight",
          "stem": "Choose the correctly built sentence.",
          "opts": [
            "The library opens at eight.",
            "Opens the library at eight.",
            "At eight the opens library.",
            "The opens library at eight."
          ],
          "ans": 0,
          "exp": "Subjek the library diikuti verba opens dan keterangan waktu."
        },
        {
          "id": "W-SUSUN-2",
          "stimulus": "Words: depends / success / on / practice / regular",
          "stem": "Choose the correctly built sentence.",
          "opts": [
            "Success depends on regular practice.",
            "Depends success regular on practice.",
            "Regular practice success depends on.",
            "On practice success regular depends."
          ],
          "ans": 0,
          "exp": "Pasangan tetap depend on dan frasa regular practice sebagai objek."
        },
        {
          "id": "W-SUSUN-3",
          "stimulus": "Words: students / the / submitted / yesterday / assignments / their",
          "stem": "Choose the correctly built sentence.",
          "opts": [
            "The students submitted their assignments yesterday.",
            "Submitted the students yesterday their assignments.",
            "Their assignments the students submitted yesterday is.",
            "Yesterday submitted their the students assignments."
          ],
          "ans": 0,
          "exp": "Urutan subjek-verba-objek-keterangan waktu adalah yang wajar."
        }
      ]
    },
    {
      "id": "W-EMAIL",
      "program": [
        "ibt"
      ],
      "section": "Writing",
      "nama": "Write an email",
      "strategi": "Email yang baik membuka dengan sapaan dan tujuan yang jelas, menyampaikan isi secara runtut, lalu menutup dengan sopan. Sesuaikan nada dengan penerima, formal untuk dosen dan lebih santai untuk teman. Latihan pilihan ganda ini adalah persiapan untuk mengenali pilihan bahasa terbaik, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Situation: Email a professor to ask for an extension. Best opening states identity, course, and purpose politely.",
        "langkah": [
          "Sapa dengan sopan.",
          "Sebutkan identitas dan mata kuliah.",
          "Nyatakan tujuan dengan jelas."
        ],
        "jawaban": "Dear Professor Lane, I am a student in your history class, and I am writing to ask about the assignment deadline.",
        "pembahasan": "Pembuka terbaik sopan, jelas identitasnya, dan langsung ke tujuan."
      },
      "latihan": [
        {
          "id": "W-EMAIL-1",
          "stimulus": "Situation: You email your professor because you will miss class due to illness.",
          "stem": "Choose the best opening.",
          "opts": [
            "Hey, I cannot come today.",
            "Dear Professor, I am writing to inform you that I will be absent from class today because I am ill.",
            "Professor, class is cancelled.",
            "To whom it may concern, illness."
          ],
          "ans": 1,
          "exp": "Pembuka formal dan jelas sesuai untuk dosen."
        },
        {
          "id": "W-EMAIL-2",
          "stimulus": "Situation: You email a friend to invite her to a study group.",
          "stem": "Choose the best closing.",
          "opts": [
            "Yours faithfully,",
            "Let me know if you can make it. See you soon!",
            "I demand your reply.",
            "Regards to the department."
          ],
          "ans": 1,
          "exp": "Penutup santai dan mengundang balasan cocok untuk teman."
        },
        {
          "id": "W-EMAIL-3",
          "stimulus": "Situation: You ask a classmate to share lecture notes.",
          "stem": "Choose the most polite request.",
          "opts": [
            "Give me your notes now.",
            "Could you please share your lecture notes from yesterday? I would really appreciate it.",
            "Notes. Yesterday. Send.",
            "You must share notes."
          ],
          "ans": 1,
          "exp": "Could you please adalah permintaan sopan dengan alasan apresiasi."
        }
      ]
    },
    {
      "id": "W-DISKUSI",
      "program": [
        "ibt"
      ],
      "section": "Writing",
      "nama": "Academic discussion",
      "strategi": "Kontribusi diskusi akademik yang baik menyatakan posisi yang jelas dan mendukungnya dengan alasan atau contoh. Tanggapi pendapat peserta lain secara spesifik agar tulisan terasa berdialog, bukan monolog. Latihan pilihan ganda ini adalah persiapan untuk mengenali kontribusi terbaik, sedangkan tugas penuhnya dikerjakan pada simulasi iBT.",
      "contoh": {
        "soal": "Professor: Should universities require community service? Best contribution states a position with a reason and example.",
        "langkah": [
          "Nyatakan posisi dengan jelas.",
          "Dukung dengan alasan.",
          "Tambahkan contoh konkret."
        ],
        "jawaban": "I agree that community service should be required because it connects classroom learning with real needs, as when students tutor children in nearby schools.",
        "pembahasan": "Kontribusi terbaik berposisi jelas, beralasan, dan bercontoh konkret."
      },
      "latihan": [
        {
          "id": "W-DISKUSI-1",
          "stimulus": "Professor: Is online learning as effective as face-to-face learning?",
          "stem": "Choose the best contribution.",
          "opts": [
            "Online learning exists.",
            "I believe online learning can be equally effective when courses include regular feedback, because students can review materials at their own pace.",
            "Learning is good.",
            "Face-to-face is a phrase."
          ],
          "ans": 1,
          "exp": "Posisi jelas disertai syarat dan alasan."
        },
        {
          "id": "W-DISKUSI-2",
          "stimulus": "Professor: Should cities invest more in public transportation?",
          "stem": "Choose the best contribution.",
          "opts": [
            "Cities have buses.",
            "Yes, investing in public transportation reduces traffic congestion and air pollution, which benefits all residents.",
            "Transportation moves people.",
            "I like cities."
          ],
          "ans": 1,
          "exp": "Posisi didukung dua alasan yang relevan."
        },
        {
          "id": "W-DISKUSI-3",
          "stimulus": "Classmate: Group projects are unfair because some students do less work. Professor: What do you think?",
          "stem": "Choose the best response to the classmate.",
          "opts": [
            "Group projects are projects.",
            "I understand that concern, but group projects can be fair if teachers assign clear roles and evaluate individual contributions.",
            "Students work.",
            "Unfair is bad."
          ],
          "ans": 1,
          "exp": "Respons menanggapi pendapat teman secara spesifik dan menawarkan solusi."
        }
      ]
    }
  ],
  "diagnostic": {
    "itp": [
      {
        "id": "diag-itp-1",
        "cluster": "L-STRATEGI",
        "stimulus": "Man: I thought the exam was on Monday. Woman: It was moved to Wednesday.",
        "stem": "When is the exam?",
        "opts": [
          "Monday",
          "Tuesday",
          "Wednesday",
          "Friday"
        ],
        "ans": 2,
        "exp": "Baris terakhir mengoreksi jadwal menjadi Rabu."
      },
      {
        "id": "diag-itp-2",
        "cluster": "L-NEGATIF",
        "stimulus": "Woman: He seldom eats breakfast.",
        "stem": "What does the woman mean?",
        "opts": [
          "He always eats breakfast",
          "He rarely eats breakfast",
          "He eats a large breakfast",
          "He never eats lunch"
        ],
        "ans": 1,
        "exp": "Seldom berarti jarang."
      },
      {
        "id": "diag-itp-3",
        "cluster": "L-IDIOM",
        "stimulus": "Man: Let us call off the game because of the storm.",
        "stem": "What will they do?",
        "opts": [
          "Start the game",
          "Cancel the game",
          "Watch the game",
          "Win the game"
        ],
        "ans": 1,
        "exp": "Call off berarti membatalkan."
      },
      {
        "id": "diag-itp-4",
        "cluster": "S-KLAUSA-TUNGGAL",
        "stimulus": "",
        "stem": "The box of tools ___ in the garage.",
        "opts": [
          "are",
          "is",
          "were",
          "have"
        ],
        "ans": 1,
        "exp": "Subjek box tunggal memakai is."
      },
      {
        "id": "diag-itp-5",
        "cluster": "S-VERBA",
        "stimulus": "",
        "stem": "The report ___ by the team yesterday.",
        "opts": [
          "wrote",
          "was written",
          "writes",
          "writing"
        ],
        "ans": 1,
        "exp": "Pasif lampau: was written."
      },
      {
        "id": "diag-itp-6",
        "cluster": "S-BENTUK-KATA",
        "stimulus": "",
        "stem": "She speaks English very ___.",
        "opts": [
          "fluent",
          "fluently",
          "fluency",
          "fluentness"
        ],
        "ans": 1,
        "exp": "Menerangkan verba speaks memakai adverbia fluently."
      },
      {
        "id": "diag-itp-7",
        "cluster": "R-KOSAKATA",
        "stimulus": "The room was vacant, so we could use it for the meeting.",
        "stem": "Vacant is closest in meaning to",
        "opts": [
          "empty",
          "crowded",
          "locked",
          "noisy"
        ],
        "ans": 0,
        "exp": "Ruangan bisa dipakai karena kosong."
      },
      {
        "id": "diag-itp-8",
        "cluster": "R-DETAIL",
        "stimulus": "The course fee includes books, meals, and a certificate.",
        "stem": "What does the fee include?",
        "opts": [
          "Books, meals, and a certificate",
          "Only books",
          "Travel and hotels",
          "A laptop"
        ],
        "ans": 0,
        "exp": "Teks menyebut buku, makanan, dan sertifikat."
      },
      {
        "id": "diag-itp-9",
        "cluster": "R-INFERENSI",
        "stimulus": "Rina studied every night for a month and passed the exam with the highest score.",
        "stem": "It can be inferred that Rina",
        "opts": [
          "was lucky only",
          "prepared seriously",
          "disliked studying",
          "skipped the exam"
        ],
        "ans": 1,
        "exp": "Belajar tiap malam menunjukkan persiapan serius."
      },
      {
        "id": "diag-itp-10",
        "cluster": "R-GAGASAN-UTAMA",
        "stimulus": "Plants need sunlight, water, and nutrients to grow well. Gardeners must provide all three in the right amounts.",
        "stem": "What is the main idea?",
        "opts": [
          "Gardeners work hard",
          "Plants need sunlight, water, and nutrients to grow",
          "Water is important",
          "Sunlight is hot"
        ],
        "ans": 1,
        "exp": "Gagasan utama mencakup tiga kebutuhan tanaman."
      }
    ],
    "ibt": [
      {
        "id": "diag-ibt-1",
        "cluster": "R-KATA",
        "stimulus": "Please rem___ to bring your passport tomorrow.",
        "stem": "Choose the completing word.",
        "opts": [
          "remember",
          "remove",
          "remain",
          "remark"
        ],
        "ans": 0,
        "exp": "Remember to bring berarti ingat untuk membawa."
      },
      {
        "id": "diag-ibt-2",
        "cluster": "R-HARIAN",
        "stimulus": "Notice: The swimming pool opens at 6 a.m. and closes at 9 p.m. daily.",
        "stem": "When does the pool close?",
        "opts": [
          "6 a.m.",
          "9 a.m.",
          "9 p.m.",
          "Midnight"
        ],
        "ans": 2,
        "exp": "Pengumuman menyebut tutup pukul 21.00."
      },
      {
        "id": "diag-ibt-3",
        "cluster": "L-RESPONS",
        "stimulus": "Speaker: Thank you for your help.",
        "stem": "Choose the best response.",
        "opts": [
          "You are welcome.",
          "I helped yesterday.",
          "Help is useful.",
          "Yes, thank you."
        ],
        "ans": 0,
        "exp": "Ucapan terima kasih dijawab you are welcome."
      },
      {
        "id": "diag-ibt-4",
        "cluster": "L-FUNGSI",
        "stimulus": "Woman: Why don't we take a break?",
        "stem": "What is the woman doing?",
        "opts": [
          "Making a suggestion",
          "Giving an order",
          "Apologizing",
          "Refusing"
        ],
        "ans": 0,
        "exp": "Why don't we adalah saran."
      },
      {
        "id": "diag-ibt-5",
        "cluster": "R-KOSAKATA",
        "stimulus": "The instructions were clear, so everyone understood the task immediately.",
        "stem": "Clear is closest in meaning to",
        "opts": [
          "easy to understand",
          "loud",
          "long",
          "difficult"
        ],
        "ans": 0,
        "exp": "Semua langsung paham karena instruksi jelas."
      },
      {
        "id": "diag-ibt-6",
        "cluster": "R-INFERENSI",
        "stimulus": "The restaurant was full and a line of people waited outside.",
        "stem": "It can be inferred that the restaurant was",
        "opts": [
          "closed",
          "popular",
          "expensive",
          "new"
        ],
        "ans": 1,
        "exp": "Penuh dan antre menunjukkan restoran diminati."
      },
      {
        "id": "diag-ibt-7",
        "cluster": "SP-ULANG",
        "stimulus": "Heard: The train arrives at platform two.",
        "stem": "Choose the exact repetition.",
        "opts": [
          "The train arrives at platform two.",
          "The train arrived at platform two.",
          "The trains arrive at platform two.",
          "The train arrives at platform three."
        ],
        "ans": 0,
        "exp": "Hanya pilihan pertama yang identik."
      },
      {
        "id": "diag-ibt-8",
        "cluster": "SP-WAWANCARA",
        "stimulus": "Interviewer: What do you do in your free time?",
        "stem": "Choose the best response.",
        "opts": [
          "Free time is free.",
          "In my free time I play badminton with my cousins because it keeps me active and is fun.",
          "Time passes.",
          "I do things."
        ],
        "ans": 1,
        "exp": "Jawaban dikembangkan dengan kegiatan dan alasan."
      },
      {
        "id": "diag-ibt-9",
        "cluster": "W-SUSUN",
        "stimulus": "Words: meeting / the / starts / noon / at",
        "stem": "Choose the correctly built sentence.",
        "opts": [
          "The meeting starts at noon.",
          "Starts meeting the at noon.",
          "At noon starts the meeting is.",
          "Meeting noon the starts at."
        ],
        "ans": 0,
        "exp": "Urutan subjek-verba-keterangan waktu yang benar."
      },
      {
        "id": "diag-ibt-10",
        "cluster": "W-EMAIL",
        "stimulus": "Situation: You thank a teacher for extra help.",
        "stem": "Choose the best sentence.",
        "opts": [
          "Thanks for nothing.",
          "Thank you very much for taking the time to help me after class.",
          "Help me again now.",
          "Teacher, help was given."
        ],
        "ans": 1,
        "exp": "Ucapan terima kasih sopan dan spesifik."
      }
    ]
  },
  "miniTest": {
    "itp": [
      {
        "id": "mini-itp-1",
        "cluster": "L-STRATEGI",
        "stimulus": "Woman: I thought the shop closed at nine. Man: It stays open until ten on Fridays.",
        "stem": "When does the shop close on Fridays?",
        "opts": [
          "At eight",
          "At nine",
          "At ten",
          "At eleven"
        ],
        "ans": 2,
        "exp": "Baris terakhir: buka sampai pukul sepuluh pada Jumat."
      },
      {
        "id": "mini-itp-2",
        "cluster": "L-SIAPA-APA-DIMANA",
        "stimulus": "Man: The letter was delivered by a courier this morning.",
        "stem": "Who delivered the letter?",
        "opts": [
          "The man",
          "A courier",
          "The post office manager",
          "A neighbor"
        ],
        "ans": 1,
        "exp": "Pelaku pengiriman adalah kurir."
      },
      {
        "id": "mini-itp-3",
        "cluster": "L-NEGATIF",
        "stimulus": "Woman: She is not unfamiliar with the software.",
        "stem": "What does the woman mean?",
        "opts": [
          "She knows the software fairly well",
          "She has never used it",
          "She dislikes it",
          "She wrote the software"
        ],
        "ans": 0,
        "exp": "Not unfamiliar berarti cukup mengenal."
      },
      {
        "id": "mini-itp-4",
        "cluster": "L-FUNGSI",
        "stimulus": "Man: How about studying together tonight?",
        "stem": "What is the man doing?",
        "opts": [
          "Making a suggestion",
          "Refusing",
          "Apologizing",
          "Complaining"
        ],
        "ans": 0,
        "exp": "How about adalah saran."
      },
      {
        "id": "mini-itp-5",
        "cluster": "L-ANDAIAN",
        "stimulus": "Woman: I wish I lived closer to campus.",
        "stem": "What does the woman mean?",
        "opts": [
          "She lives near campus",
          "She does not live near campus",
          "She will move tomorrow",
          "She dislikes campus"
        ],
        "ans": 1,
        "exp": "Wish lived menunjukkan kenyataan sebaliknya."
      },
      {
        "id": "mini-itp-6",
        "cluster": "S-KLAUSA-TUNGGAL",
        "stimulus": "",
        "stem": "Everyone in the class ___ a textbook.",
        "opts": [
          "have",
          "has",
          "are having",
          "were"
        ],
        "ans": 1,
        "exp": "Everyone tunggal memakai has."
      },
      {
        "id": "mini-itp-7",
        "cluster": "S-KLAUSA-GANDA",
        "stimulus": "",
        "stem": "The man ___ called yesterday is my uncle.",
        "opts": [
          "which",
          "who",
          "whose book",
          "whom book"
        ],
        "ans": 1,
        "exp": "Klausa adjektiva untuk orang sebagai subjek memakai who."
      },
      {
        "id": "mini-itp-8",
        "cluster": "S-VERBA",
        "stimulus": "",
        "stem": "She has ___ in Jakarta since 2020.",
        "opts": [
          "live",
          "lived",
          "lives",
          "living"
        ],
        "ans": 1,
        "exp": "Present perfect: has lived."
      },
      {
        "id": "mini-itp-9",
        "cluster": "S-STRUKTUR-KHUSUS",
        "stimulus": "",
        "stem": "The job requires patience, skill, and ___.",
        "opts": [
          "to be careful",
          "carefulness in working",
          "care",
          "carefully"
        ],
        "ans": 2,
        "exp": "Paralelisme nomina: patience, skill, and care."
      },
      {
        "id": "mini-itp-10",
        "cluster": "S-KATA-FUNGSI",
        "stimulus": "",
        "stem": "There is ___ milk left in the bottle.",
        "opts": [
          "few",
          "many",
          "little",
          "several"
        ],
        "ans": 2,
        "exp": "Milk tak terhitung memakai little."
      },
      {
        "id": "mini-itp-11",
        "cluster": "R-KOSAKATA",
        "stimulus": "The hike was exhausting, and everyone slept early that night.",
        "stem": "Exhausting is closest in meaning to",
        "opts": [
          "very tiring",
          "very short",
          "exciting",
          "dangerous"
        ],
        "ans": 0,
        "exp": "Semua tidur awal karena sangat melelahkan."
      },
      {
        "id": "mini-itp-12",
        "cluster": "R-REFERENSI",
        "stimulus": "The city built a new park. It has a lake and a playground.",
        "stem": "It refers to",
        "opts": [
          "the city",
          "the new park",
          "the lake",
          "the playground"
        ],
        "ans": 1,
        "exp": "Yang memiliki danau dan taman bermain adalah taman baru."
      },
      {
        "id": "mini-itp-13",
        "cluster": "R-DETAIL",
        "stimulus": "Tickets cost 50 thousand rupiah for adults and 25 thousand for children.",
        "stem": "How much is a child ticket?",
        "opts": [
          "25 thousand rupiah",
          "50 thousand rupiah",
          "75 thousand rupiah",
          "Free"
        ],
        "ans": 0,
        "exp": "Teks menyebut tiket anak 25 ribu rupiah."
      },
      {
        "id": "mini-itp-14",
        "cluster": "R-INFERENSI",
        "stimulus": "The ground was wet and puddles covered the street in the morning.",
        "stem": "It can be inferred that",
        "opts": [
          "it rained during the night",
          "the street was new",
          "people washed the street",
          "it was summer"
        ],
        "ans": 0,
        "exp": "Tanah basah dan genangan menunjukkan hujan semalam."
      },
      {
        "id": "mini-itp-15",
        "cluster": "R-GAGASAN-UTAMA",
        "stimulus": "Exercise strengthens the heart, builds muscles, and improves mood. Doctors therefore recommend being active every day.",
        "stem": "What is the main idea?",
        "opts": [
          "Doctors are active",
          "Exercise has many health benefits",
          "Muscles are strong",
          "Mood changes daily"
        ],
        "ans": 1,
        "exp": "Paragraf membahas manfaat olahraga."
      }
    ],
    "ibt": [
      {
        "id": "mini-ibt-1",
        "cluster": "R-KATA",
        "stimulus": "The results were surpr___ to everyone.",
        "stem": "Choose the completing word.",
        "opts": [
          "surprising",
          "surprise party",
          "surround",
          "survey"
        ],
        "ans": 0,
        "exp": "Surprising cocok menerangkan results."
      },
      {
        "id": "mini-ibt-2",
        "cluster": "R-HARIAN",
        "stimulus": "Email: The meeting has been moved from Tuesday to Thursday at 10 a.m.",
        "stem": "When is the meeting now?",
        "opts": [
          "Tuesday at 10 a.m.",
          "Thursday at 10 a.m.",
          "Thursday evening",
          "Tuesday evening"
        ],
        "ans": 1,
        "exp": "Rapat dipindah ke Kamis pukul 10.00."
      },
      {
        "id": "mini-ibt-3",
        "cluster": "L-RESPONS",
        "stimulus": "Speaker: I am sorry for being late.",
        "stem": "Choose the best response.",
        "opts": [
          "That is okay. Please take a seat.",
          "Late is a word.",
          "Yes, you are late yesterday.",
          "The seat is taken."
        ],
        "ans": 0,
        "exp": "Permintaan maaf diterima dengan wajar."
      },
      {
        "id": "mini-ibt-4",
        "cluster": "L-STRATEGI",
        "stimulus": "Man: I thought the concert was free. Woman: Tickets cost twenty dollars.",
        "stem": "How much are the tickets?",
        "opts": [
          "Free",
          "Ten dollars",
          "Twenty dollars",
          "Fifty dollars"
        ],
        "ans": 2,
        "exp": "Baris terakhir menyebut harga dua puluh dolar."
      },
      {
        "id": "mini-ibt-5",
        "cluster": "L-IDIOM",
        "stimulus": "Woman: The exam was a piece of cake.",
        "stem": "What does the woman mean?",
        "opts": [
          "The exam was easy",
          "The exam was about cake",
          "The exam was long",
          "The exam was sweet"
        ],
        "ans": 0,
        "exp": "Idiom berarti sangat mudah."
      },
      {
        "id": "mini-ibt-6",
        "cluster": "R-DETAIL",
        "stimulus": "The museum is open every day except Monday.",
        "stem": "On which day is the museum closed?",
        "opts": [
          "Sunday",
          "Monday",
          "Tuesday",
          "Friday"
        ],
        "ans": 1,
        "exp": "Teks menyebut tutup pada Senin."
      },
      {
        "id": "mini-ibt-7",
        "cluster": "R-ORGANISASI",
        "stimulus": "Smoking harms the lungs. It also increases the risk of heart disease. Therefore, quitting smoking improves overall health.",
        "stem": "How is the passage organized?",
        "opts": [
          "Sequence",
          "Cause and effect",
          "Comparison",
          "Definition"
        ],
        "ans": 1,
        "exp": "Sebab dan akibat kesehatan disusun berurutan."
      },
      {
        "id": "mini-ibt-8",
        "cluster": "SP-ULANG",
        "stimulus": "Heard: Please sign your name at the bottom.",
        "stem": "Choose the exact repetition.",
        "opts": [
          "Please sign your name at the bottom.",
          "Please sign your names at the bottom.",
          "Please write your name at the bottom.",
          "Please sign your name at the top."
        ],
        "ans": 0,
        "exp": "Hanya pilihan pertama identik."
      },
      {
        "id": "mini-ibt-9",
        "cluster": "SP-WAWANCARA",
        "stimulus": "Interviewer: Why do you want to learn English?",
        "stem": "Choose the best response.",
        "opts": [
          "English is a language.",
          "I want to learn English because it will help me study abroad and communicate with people from many countries.",
          "Learning is hard.",
          "I want things."
        ],
        "ans": 1,
        "exp": "Jawaban disertai dua alasan jelas."
      },
      {
        "id": "mini-ibt-10",
        "cluster": "W-SUSUN",
        "stimulus": "Words: she / carefully / the / read / instructions",
        "stem": "Choose the correctly built sentence.",
        "opts": [
          "She carefully read the instructions.",
          "Carefully she the instructions read is.",
          "The instructions she carefully read yesterday is.",
          "Read she carefully instructions the."
        ],
        "ans": 0,
        "exp": "Urutan subjek-adverbia-verba-objek yang benar."
      },
      {
        "id": "mini-ibt-11",
        "cluster": "W-EMAIL",
        "stimulus": "Situation: You ask your professor for a recommendation letter.",
        "stem": "Choose the best sentence.",
        "opts": [
          "Write me a letter now.",
          "I would be grateful if you could write a recommendation letter for my scholarship application.",
          "Letters are important.",
          "Professor, recommendation."
        ],
        "ans": 1,
        "exp": "Permintaan sopan dan jelas tujuannya."
      },
      {
        "id": "mini-ibt-12",
        "cluster": "W-DISKUSI",
        "stimulus": "Professor: Should students use phones in class?",
        "stem": "Choose the best contribution.",
        "opts": [
          "Phones exist.",
          "I think phones should be allowed only for class activities, because they can help research but also distract students.",
          "Class is in school.",
          "Students have phones."
        ],
        "ans": 1,
        "exp": "Posisi seimbang dengan alasan dua sisi."
      },
      {
        "id": "mini-ibt-13",
        "cluster": "R-KOSAKATA",
        "stimulus": "The task was simple, so she finished it in five minutes.",
        "stem": "Simple is closest in meaning to",
        "opts": [
          "easy",
          "long",
          "important",
          "new"
        ],
        "ans": 0,
        "exp": "Selesai lima menit menunjukkan tugas mudah."
      },
      {
        "id": "mini-ibt-14",
        "cluster": "R-INFERENSI",
        "stimulus": "He wore a suit and carried a briefcase to the interview.",
        "stem": "It can be inferred that he wanted to",
        "opts": [
          "look professional",
          "go swimming",
          "sleep early",
          "avoid the interview"
        ],
        "ans": 0,
        "exp": "Setelan dan tas kerja menunjukkan ingin tampil profesional."
      },
      {
        "id": "mini-ibt-15",
        "cluster": "L-CERAMAH",
        "stimulus": "Speaker: Photosynthesis is the process by which plants make food using sunlight, water, and air.",
        "stem": "What is the talk mainly about?",
        "opts": [
          "How plants make food",
          "Types of sunlight",
          "Water pollution",
          "Air quality"
        ],
        "ans": 0,
        "exp": "Ceramah menjelaskan fotosintesis."
      }
    ]
  },
  "kartuStrategi": [
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Skim dulu, detail kemudian",
      "isi": "Luangkan sekitar satu menit memetakan judul, kalimat pertama tiap paragraf, dan penutup. Jawab soal global dari peta itu; soal detail baru dicari kalimat sumbernya."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Anggaran waktu per passage",
      "isi": "Tetapkan batas kasar per bacaan sebelum mulai dan patuhi. Satu soal sulit tidak boleh memakan waktu tiga soal mudah berikutnya."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Kosakata: jawab cepat",
      "isi": "Soal makna kata biasanya bisa diputuskan dari konteks terdekat. Ganti kata target dengan tiap pilihan; bila ragu lebih dari setengah menit, tandai dan lanjut."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Tandai kata pengecualian",
      "isi": "NOT, EXCEPT, dan least membalik tugas soal. Coret tiga pilihan yang terbukti ada di teks; sisanya jawabanmu."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Parafrase adalah tanda benar",
      "isi": "Jawaban benar jarang menyalin kalimat teks persis. Pilihan yang mengulang kata teks tetapi mengubah hubungan sebab-akibat biasanya pengecoh."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Inferensi harus berpijak",
      "isi": "Simpulan yang benar selalu bisa ditunjuk buktinya di dua kalimat atau lebih. Tolak pilihan mutlak always/never bila teks tidak sekuat itu."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Rujukan: uji substitusi",
      "isi": "Untuk it/they/this, masukkan kandidat rujukan ke kalimat dan baca ulang. Rujukan yang membuat kalimat janggal gugur."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Tujuan penulis lewat fungsi",
      "isi": "Soal why does the author mention menanyakan fungsi contoh, bukan isi contoh. Tanya: kalimat ini membuktikan poin apa?"
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Ringkasan: buang detail kecil",
      "isi": "Ringkasan terbaik memuat ide utama plus penopang terbesar. Pilihan berisi angka, nama, atau contoh tunggal hampir selalu terlalu sempit."
    },
    {
      "section": "Reading",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Tebak teredukasi di akhir",
      "isi": "Tidak ada hukuman tebakan pada latihan ini: jangan kosongkan. Eliminasi dua pilihan paling lemah, lalu pilih yang paling sejalan dengan nada teks."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Baris terakhir menentukan",
      "isi": "Pada dialog pendek, jawaban sering lahir dari kalimat terakhir pembicara kedua. Fokus penuh di ujung, bukan di pembuka basa-basi."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Sinonim, bukan gema",
      "isi": "Pilihan yang mengulang kata persis dari audio sering pengecoh. Cari parafrase maknanya."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Bedakan urusan kelas vs isi kuliah",
      "isi": "Pengumuman jadwal, tugas, dan ujian adalah konteks; soal ide pokok menanyakan topik bahasan, bukan urusan administratifnya."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Catat penanda urutan",
      "isi": "First, next, however, in contrast, dan finally adalah rambu struktur. Catat singkat; soal organisasi dan simpulan bergantung padanya."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Negatif terselubung",
      "isi": "Hardly, rarely, seldom, scarcely berarti hampir tidak pernah. Dengarkan kata kecil ini karena membalik makna kalimat."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Sikap lewat intonasi",
      "isi": "Kejutan, ragu, dan antusiasme terdengar dari nada dan pengulangan. Soal attitude dijawab dari cara bicara, bukan isi harfiah."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Contoh untuk apa",
      "isi": "Bila dosen memberi contoh, tanya fungsinya: mengilustrasikan definisi, membandingkan, atau menyangkal. Itu pola soal fungsi contoh."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Angka dan waktu: tulis",
      "isi": "Jam, tanggal, harga, dan jumlah mudah tertukar. Tulis segera; koreksi jadwal di akhir dialog adalah jebakan klasik."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Antisipasi sebelum audio",
      "isi": "Baca pilihan jawaban sekilas sebelum rekaman mulai bila format memungkinkan. Kamu jadi tahu detail apa yang harus ditangkap."
    },
    {
      "section": "Listening",
      "program": [
        "itp",
        "ibt"
      ],
      "judul": "Jangan terpaku satu soal",
      "isi": "Audio tidak menunggu. Bila satu soal hilang, lepaskan dan siapkan telinga untuk soal berikutnya; panik berantai lebih mahal."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Cari subjek dan verba dulu",
      "isi": "Setiap kalimat butuh pasangan subjek-verba. Temukan keduanya sebelum menilai pilihan; sisanya keterangan."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Abaikan frasa penyela",
      "isi": "Frasa preposisi dan klausa sisipan di antara subjek dan verba tidak mengubah jumlah subjek. Tutup secara mental, lalu uji kesesuaian."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Kelas kata dari posisi",
      "isi": "Posisi kosong menentukan kelas kata: setelah artikel nomina, sebelum nomina adjektiva, menerangkan verba adverbia."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Paralelisme daftar",
      "isi": "Unsur sejajar harus seform: semua gerund, semua nomina, atau semua klausa. Yang bentuknya menyimpang adalah kesalahan."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Inversi setelah negatif",
      "isi": "Never, seldom, rarely di awal kalimat membalik urutan verba bantu dan subjek: Never have I seen..."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Pasangan tetap preposisi",
      "isi": "Interested in, depend on, responsible for: hafalkan sebagai satu paket. Soal written expression sering menyerang pasangan ini."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Perbandingan harus sebanding",
      "isi": "Bandingkan hal sejenis: the climate of X is milder than that of Y. Tambahkan that/those bila perlu."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Artikel dari bunyi",
      "isi": "A/an mengikuti bunyi awal kata berikutnya, bukan hurufnya: an hour, a university."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Kuantifier hitung vs massa",
      "isi": "Few/many untuk terhitung jamak, little/much untuk tak terhitung. A few dan a little bernada positif; few/little saja bernada negatif."
    },
    {
      "section": "Structure & Written Expression",
      "program": [
        "itp"
      ],
      "judul": "Satu kesalahan per soal",
      "isi": "Pada written expression tepat satu bagian salah. Uji tiap bagian bergiliran dan jangan mengubah yang sudah benar."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Jawab langsung di kalimat pertama",
      "isi": "Mulai dengan posisi atau jawaban inti, baru alasan. Penilai mendengar struktur, bukan menunggu kesimpulan di akhir."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Satu alasan, satu contoh",
      "isi": "Rumus aman: pendapat + karena + contoh konkret singkat. Dua contoh setengah jadi kalah dari satu contoh tuntas."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Jaga tempo, bukan kecepatan",
      "isi": "Bicara stabil dengan jeda pendek antar gagasan. Terburu-buru membuat akhir kalimat hilang dan sulit dinilai."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Ulang persis: tangkap ekor kalimat",
      "isi": "Pada Listen and Repeat, kata fungsi kecil di akhir mudah hilang. Dengarkan sampai selesai sebelum mulai bicara."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Kelompok kata, bukan kata per kata",
      "isi": "Ulangi dalam frasa bermakna. Menghafal bunyi per kata membuat urutan mudah tertukar."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Wawancara: kembangkan 3 langkah",
      "isi": "Jawaban + alasan + pengalaman singkat. Jawaban satu kalimat terasa belum mengembangkan gagasan."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Penanda transisi seperlunya",
      "isi": "First, for example, however, so membantu penilai mengikuti alur. Jangan menumpuk penanda tanpa isi."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Salah ucap? Lanjut",
      "isi": "Memperbaiki diri sekali itu wajar; berhenti lama lebih merugikan. Selesaikan gagasanmu."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Volume dan artikulasi",
      "isi": "Suara jelas dan akhir kata terdengar, terutama -s dan -ed. Rekaman yang pelan menyembunyikan kemampuanmu."
    },
    {
      "section": "Speaking",
      "program": [
        "ibt"
      ],
      "judul": "Tutup dengan simpulan pendek",
      "isi": "Akhiri dengan satu kalimat penegas posisi. Penutup rapi memberi kesan jawaban terencana."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Rencana 1 menit",
      "isi": "Tulis posisi dan dua alasan sebelum mengetik. Kerangka mencegah tulisan berputar dan kehabisan waktu di tengah."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Kalimat topik tiap paragraf",
      "isi": "Paragraf dibuka klaim jelas, diikuti bukti. Penilai memindai kalimat topik untuk menilai organisasi."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Email: tujuan di awal",
      "isi": "Sapaan, tujuan dalam satu kalimat, isi runtut, penutup sopan. Nada menyesuaikan penerima: formal untuk dosen."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Diskusi: tanggapi orang lain",
      "isi": "Sebut pendapat peserta lain secara spesifik lalu setuju/beda dengan alasan. Monolog tanpa dialog terasa tidak menjawab tugas."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Susun kalimat dari intinya",
      "isi": "Temukan subjek dan verba utama dulu, baru letakkan keterangan. Pasangan tetap seperti interested in jangan dipisah."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Variasi struktur secukupnya",
      "isi": "Campur kalimat sederhana dan majemuk yang kamu kuasai. Kalimat rumit yang salah lebih buruk dari kalimat jernih yang benar."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Kata penghubung tepat guna",
      "isi": "However untuk pertentangan, therefore untuk akibat, for example untuk ilustrasi. Salah penghubung mengaburkan logika."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Contoh konkret menguatkan",
      "isi": "Satu contoh nyata per alasan lebih meyakinkan daripada tiga klaim umum tanpa bukti."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Sisakan waktu periksa",
      "isi": "Berhenti menulis sebelum batas dan periksa subjek-verba, artikel, dan ejaan kata yang sering salah."
    },
    {
      "section": "Writing",
      "program": [
        "ibt"
      ],
      "judul": "Panjang bukan tujuan",
      "isi": "Tulisan tuntas dan terorganisasi mengalahkan tulisan panjang yang berantakan. Selesaikan, jangan tambah paragraf baru di menit akhir."
    }
  ],
  "simulasi": [
    {
      "nama": "Simulasi TOEFL ITP Set 1",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-itp/"
    },
    {
      "nama": "Simulasi TOEFL ITP Set 2",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-itp-set-2/"
    },
    {
      "nama": "Simulasi TOEFL ITP Set 3",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-itp-set-3/"
    },
    {
      "nama": "Simulasi TOEFL ITP Set 4",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-itp-set-4/"
    },
    {
      "nama": "Simulasi TOEFL iBT Set 1",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-ibt-set-1/"
    },
    {
      "nama": "Simulasi TOEFL iBT Set 2",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-ibt-set-2/"
    },
    {
      "nama": "Simulasi TOEFL iBT Set 3",
      "url": "https://pintaralakita.pages.dev/simulasi-toefl-ibt-set-3/"
    }
  ]
};
