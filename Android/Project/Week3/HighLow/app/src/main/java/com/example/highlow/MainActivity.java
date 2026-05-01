package com.example.highlow;

import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import java.util.Random;

public class MainActivity extends AppCompatActivity {

    private EditText guessEditText;
    private Button guessButton;
    private TextView hintTextView;

    private int computerNumber;
    private Random random = new Random();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        guessEditText = findViewById(R.id.guessEditText);
        guessButton = findViewById(R.id.guessButton);
        hintTextView = findViewById(R.id.hintTextView);

        startNewGame();

        guessButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                checkGuess();
            }
        });
    }

    private void startNewGame() {
        computerNumber = random.nextInt(100) + 1;
        // UI 초기화
        hintTextView.setText("1~100 사이의 숫자를 맞춰보세요!");
        guessEditText.setText("");
    }

    private void checkGuess() {
        String guessString = guessEditText.getText().toString();

        if (guessString.isEmpty()) {
            Toast.makeText(this, "숫자를 입력해주세요.", Toast.LENGTH_SHORT).show();
            return;
        }

        int playerGuess = Integer.parseInt(guessString);

        if (playerGuess > computerNumber) {
            hintTextView.setText("Down!");
        } else if (playerGuess < computerNumber) {
            hintTextView.setText("Up!");
        } else {
            hintTextView.setText("축하합니다! 정답입니다!");
            startNewGame();
        }

        guessEditText.setText("");
    }
}