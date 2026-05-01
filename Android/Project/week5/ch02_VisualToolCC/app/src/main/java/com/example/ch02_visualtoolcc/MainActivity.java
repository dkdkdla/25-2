package com.example.ch02_visualtoolcc;

import android.os.Bundle;
import android.view.View;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }

    public void onGoClicked(View v) {
        Toast.makeText(this, "Let's go!", Toast.LENGTH_SHORT).show();
    }
}