package com.example.a01_graphic;

import android.os.Bundle;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        // XML 레이아웃 대신 커스텀 뷰(MyView) 객체를 생성하여 화면에 설정합니다.
        MyView w = new MyView(this);
        setContentView(w);
    }
}