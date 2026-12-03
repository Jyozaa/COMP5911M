import static org.hamcrest.CoreMatchers.is;
import static org.hamcrest.CoreMatchers.sameInstance;
import static org.hamcrest.MatcherAssert.assertThat;

import java.awt.Color;
import java.awt.Graphics;
import java.awt.image.BufferedImage;
import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

import org.junit.Before;
import org.junit.Test;

public class SpriteTest{
    private Sprite testSprite;

    @Before
    public void setUp(){
        testSprite = new Sprite(null, 0, 0, 10, 10);
    }

    // Checks that the sprite keeps its image and initial bounds.
    @Test
    public void creation(){
        BufferedImage img = new BufferedImage(2, 2, BufferedImage.TYPE_INT_ARGB);
        testSprite = new Sprite(img, -3, 5, 7, 9);
        assertThat(testSprite.img, sameInstance(img));
        assertThat(testSprite.topLeftX, is(-3));
        assertThat(testSprite.topLeftY, is(5));
        assertThat(testSprite.width, is(7));
        assertThat(testSprite.height, is(9));
    }

    // Checks that the sprite moves right and up without changing its size.
    @Test
    public void shift(){
        testSprite.shift(5, -5);
        checkPosition(5, -5);
    }

    // Checks that the sprite moves left and down without changing its size.
    @Test
    public void oppositeShift(){
        testSprite.shift(-5, 5);
        checkPosition(-5, 5);
    }

    // Checks movement from a non-zero position without changing size or image.
    @Test
    public void shiftFromPosition(){
        BufferedImage img = new BufferedImage(2, 2, BufferedImage.TYPE_INT_ARGB);
        testSprite = new Sprite(img, -3, 5, 7, 9);
        testSprite.shift(5, -9);
        assertThat(testSprite.topLeftX, is(2));
        assertThat(testSprite.topLeftY, is(-4));
        assertThat(testSprite.width, is(7));
        assertThat(testSprite.height, is(9));
        assertThat(testSprite.img, sameInstance(img));
    }

    // Checks that horizontal movement leaves the Y coordinate and size unchanged.
    @Test
    public void horizontalShift(){
        testSprite.shift(4, 0);
        checkPosition(4, 0);
    }

    // Checks that vertical movement leaves the X coordinate and size unchanged.
    @Test
    public void verticalShift(){
        testSprite.shift(0, -4);
        checkPosition(0, -4);
    }

    // Checks that zero movement leaves the position and size unchanged.
    @Test
    public void zeroShift(){
        testSprite.shift(0, 0);
        checkPosition(0, 0);
    }

    // Checks the position and bottom right corner after repeated shifts.
    @Test
    public void repeatedShift(){
        testSprite.shift(5, -5);
        testSprite.shift(-2, 8);
        checkPosition(3, 3);
        assertThat(testSprite.bottomRightX(), is(13));
        assertThat(testSprite.bottomRightY(), is(13));
    }

    // Checks that shifting the sprite changes intersection results in both directions.
    @Test
    public void shiftedIntersection(){
        Rectangle box0 = new Rectangle(0, 15, 10, 10);
        assertThat(testSprite.intersects(box0), is(false));
        assertThat(box0.intersects(testSprite), is(false));
        testSprite.shift(0, 10);
        assertThat(testSprite.intersects(box0), is(true));
        assertThat(box0.intersects(testSprite), is(true));
    }

    // Checks that the shifted sprite is drawn within its expected bounds.
    @Test
    public void drawing(){
        BufferedImage img = new BufferedImage(1, 1, BufferedImage.TYPE_INT_ARGB);
        img.setRGB(0, 0, Color.RED.getRGB());
        testSprite = new Sprite(img, 2, 3, 4, 5);
        testSprite.shift(3, 2);
        BufferedImage canvas = new BufferedImage(12, 12, BufferedImage.TYPE_INT_ARGB);
        Graphics g = canvas.getGraphics();
        try{
            testSprite.draw(g);
        }finally{
            g.dispose();
        }
        assertThat(canvas.getRGB(5, 5), is(Color.RED.getRGB()));
        assertThat(canvas.getRGB(8, 9), is(Color.RED.getRGB()));
        assertThat(canvas.getRGB(4, 5), is(0));
        assertThat(canvas.getRGB(5, 4), is(0));
        assertThat(canvas.getRGB(9, 5), is(0));
        assertThat(canvas.getRGB(5, 10), is(0));
    }

    // Checks that the demonstration prints success without also printing failure.
    @Test
    public void demonstrationOutput(){
        ByteArrayOutputStream output = new ByteArrayOutputStream();
        PrintStream original = System.out;
        PrintStream captured = new PrintStream(output);
        try{
            System.setOut(captured);
            Sprite.main(new String[0]);
        }finally{
            System.setOut(original);
            captured.close();
        }
        assertThat(output.toString(), is("Test sprite" + System.lineSeparator()
                                        + "Sprite test pass" + System.lineSeparator()));
    }

    private void checkPosition(int x, int y){
        assertThat(testSprite.topLeftX, is(x));
        assertThat(testSprite.topLeftY, is(y));
        assertThat(testSprite.width, is(10));
        assertThat(testSprite.height, is(10));
    }
}
