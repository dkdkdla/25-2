package com.example.a05_implicitintent;

import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }

    public void onClick(View view) {
        Intent intent = null;
        switch (view.getId()) {
            case R.id.web:
                intent = new Intent(Intent.ACTION_VIEW,
                        Uri.parse("http://www.google.com")); // 암시적 인텐트로 웹페이지를 본다.
                break;
            case R.id.call:
                intent = new Intent(Intent.ACTION_DIAL,
                        Uri.parse("tel:(+82)12345789")); // 암시적 인텐트로 전화를 건다.
                break;
            case R.id.map:
                intent = new Intent(Intent.ACTION_VIEW,
                        Uri.parse("geo:37.30,127.2?z=10")); // 암시적 인텐트로 지도를 본다.
                // 이것은 실제 장치에서만 가능 하다.
                break;
            case R.id.contact:
                intent = new Intent(Intent.ACTION_VIEW,
                        Uri.parse("content://contacts/people/")); // 암시적 인텐트로 연락처를 본다.
                break;
        }
        if (intent != null) {
            startActivity(intent);
        }
    }
}