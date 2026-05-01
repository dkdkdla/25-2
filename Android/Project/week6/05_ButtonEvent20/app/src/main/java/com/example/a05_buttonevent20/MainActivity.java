package com.example.a05_buttonevent20;

import android.graphics.Color;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.ImageView;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    private ImageView clothingImageVIew;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        clothingImageVIew = findViewById(R.id.clothingImageView);

        Button colorButton1 = findViewById(R.id.colorButton1);
        Button colorButton2 = findViewById(R.id.colorButton2);
        Button colorButton3 = findViewById(R.id.colorButton3);
        Button colorButton4 = findViewById(R.id.colorButton4);

        colorButton1.setOnClickListener(new View.OnClickListener(){
            @Override
            public void onClick(View v) {
                changeClothingColor(Color.RED);
            }
        });

        colorButton2.setOnClickListener(new View.OnClickListener(){
            @Override
            public void onClick(View v){
                changeClothingColor(Color.BLUE);
            }
        });

        colorButton3.setOnClickListener(new View.OnClickListener(){
            @Override
            public void onClick(View v){
                changeClothingColor(Color.GREEN);
            }
        });

        colorButton4.setOnClickListener(new View.OnClickListener(){
            @Override
            public void onClick(View V) {
                changeClothingColor(Color.YELLOW);
            }
        });
    }
    private void changeClothingColor(int color) {
        clothingImageVIew.setBackgroundColor(color);
    }
}