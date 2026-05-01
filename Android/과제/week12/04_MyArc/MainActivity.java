package com.example.a04_myarc;

import android.os.Bundle;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        // XML 레이아웃 대신 MyView 객체를 직접 생성하여 화면에 표시
        setContentView(new MyView(this));
    }
}