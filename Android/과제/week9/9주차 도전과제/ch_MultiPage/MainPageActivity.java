package com.example.ch_multipage;

import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;

import androidx.appcompat.app.AppCompatActivity;

public class MainPageActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main_page);

        Button btnSubPage1 = findViewById(R.id.button_subpage1);
        Button btnSubPage2 = findViewById(R.id.button_subpage2);
        Button btnSubPage3 = findViewById(R.id.button_subpage3);

        btnSubPage1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Intent intent = new Intent(MainPageActivity.this, SubPage1Activity.class);
                startActivity(intent);
            }
        });

        btnSubPage2.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Intent intent = new Intent(MainPageActivity.this, SubPage2Activity.class);
                startActivity(intent);
            }
        });

        btnSubPage3.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Intent intent = new Intent(MainPageActivity.this, SubPage3Activity.class);
                startActivity(intent);
            }
        });
    }
}