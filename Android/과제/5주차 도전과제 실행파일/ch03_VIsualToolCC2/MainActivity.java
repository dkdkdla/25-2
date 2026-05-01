package com.example.ch03_visualtoolcc2;

import android.content.res.ColorStateList;
import android.graphics.Color;
import android.os.Bundle;
import android.view.View;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

import java.util.Random;

public class MainActivity extends AppCompatActivity {

    private final int[] palette = new int[] {
            Color.parseColor("#3F51B5"), // indigo
            Color.parseColor("#673AB7"), // deep purple
            Color.parseColor("#009688"), // teal
            Color.parseColor("#FFC107"), // amber
            Color.parseColor("#4CAF50"), // green
            Color.parseColor("#2196F3")  // blue
    };
    private final Random rnd = new Random();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }

    // 모든 버튼의 android:onClick="changeColor"
    public void changeColor(View v) {
        int color = palette[rnd.nextInt(palette.length)];
        ViewCompat.setBackgroundTintList(v, ColorStateList.valueOf(color));
    }
}