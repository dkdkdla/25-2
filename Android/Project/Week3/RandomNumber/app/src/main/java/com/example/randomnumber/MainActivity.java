package com.example.randomnumber;

import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
import java.util.Random;

public class MainActivity extends AppCompatActivity {

    private TextView textViewRandomNumber;
    private Button generateButton; // 1. 버튼 변수 추가

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        // XML의 뷰들과 변수를 연결
        textViewRandomNumber = findViewById(R.id.textViewRandomNumber);
        generateButton = findViewById(R.id.buttonGenerateRandom); // XML 버튼 ID

        // 2. 버튼을 클릭했을 때의 동작을 정의 (클릭 리스너 설정)
        generateButton.setOnClickListener(view -> {
            generateRandomNumber(); // 3. 버튼이 클릭되면 난수 생성 메서드 호출
        });
    }

    /**
     * 0부터 99 사이의 난수를 생성하여 텍스트뷰에 표시하는 메서드
     */
    private void generateRandomNumber() {
        Random random = new Random();
        int randomNumber = random.nextInt(100); // 0부터 99까지의 난수 생성

        // "난수: [숫자]" 형태의 문자열로 만들어 텍스트뷰에 설정
        textViewRandomNumber.setText("난수: " + String.valueOf(randomNumber));
    }
}