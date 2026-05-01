package com.example.ch01_loginscreen;

import android.os.Bundle;
import android.view.View;
import android.widget.EditText;
import android.widget.TextView;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

public class MainActivity extends AppCompatActivity {

    private EditText editId, editPw;
    private TextView resultText;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        editId = findViewById(R.id.editId);
        editPw = findViewById(R.id.editPw);
        resultText = findViewById(R.id.resultText);
    }

    // 로그인 버튼
    public void onLoginClicked(View v) {
        String id = editId.getText().toString();
        String pw = editPw.getText().toString();
        resultText.setText("ID: " + id + "\nPW: " + pw);
    }

    // 회원 가입 버튼 (예시 처리)
    public void onSignupClicked(View v) {
        resultText.setText("회원 가입 버튼이 눌렸습니다.");
    }
}