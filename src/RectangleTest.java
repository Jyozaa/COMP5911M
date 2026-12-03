import static org.hamcrest.CoreMatchers.is;
import static org.hamcrest.MatcherAssert.assertThat;

import org.junit.Before;
import org.junit.Test;

public class RectangleTest{
    private Rectangle box0;

    @Before
    public void setUp(){
        box0 = new Rectangle(0, 0, 10, 10);
    }

    // Checks that the rectangle keeps its starting position and dimensions.
    @Test
    public void creation(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.topLeftX, is(-3));
        assertThat(box1.topLeftY, is(5));
        assertThat(box1.width, is(7));
        assertThat(box1.height, is(9));
    }

    // Checks the coordinates of the bottom right corner.
    @Test
    public void bottomRightCorner(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.bottomRightX(), is(4));
        assertThat(box1.bottomRightY(), is(14));
    }

    // Checks that a value inside the range returns true.
    @Test
    public void rangeInside(){
        assertThat(box0.valueInRange(0, -5, 5), is(true));
    }

    // Checks that both ends of the range are included.
    @Test
    public void rangeBounds(){
        assertThat(box0.valueInRange(-5, -5, 5), is(true));
        assertThat(box0.valueInRange(5, -5, 5), is(true));
    }

    // Checks that values outside the range return false.
    @Test
    public void rangeOutside(){
        assertThat(box0.valueInRange(-6, -5, 5), is(false));
        assertThat(box0.valueInRange(6, -5, 5), is(false));
    }

    // Checks a pair of overlapping rectangles in both directions.
    @Test
    public void intersection(){
        box0 = new Rectangle(0, 5, 10, 5);
        checkIntersection(new Rectangle(0, 0, 10, 10), true);
    }

    // Checks intersection when rectangles overlap partly on the Y axis.
    @Test
    public void partialVerticalOverlap(){
        checkIntersection(new Rectangle(0, 5, 10, 10), true);
    }

    // Checks intersection when rectangles overlap partly on the X axis.
    @Test
    public void partialHorizontalOverlap(){
        checkIntersection(new Rectangle(5, 0, 10, 10), true);
    }

    // Checks that crossing rectangles intersect without containing each other's corners.
    @Test
    public void crossIntersection(){
        box0 = new Rectangle(0, 4, 10, 2);
        checkIntersection(new Rectangle(4, 0, 2, 10), true);
    }

    // Checks that a small overlap on both axes counts as intersection.
    @Test
    public void smallIntersection(){
        checkIntersection(new Rectangle(9, 9, 10, 10), true);
    }

    // Checks that a rectangle inside another intersects in both directions.
    @Test
    public void containment(){
        checkIntersection(new Rectangle(2, 2, 3, 3), true);
    }

    // Checks that rectangles with identical bounds intersect in both directions.
    @Test
    public void identicalRectangles(){
        checkIntersection(new Rectangle(0, 0, 10, 10), true);
    }

    // Checks that rectangles separated on the X axis do not intersect.
    @Test
    public void separateHorizontally(){
        checkIntersection(new Rectangle(11, 0, 10, 10), false);
        checkIntersection(new Rectangle(-11, 0, 10, 10), false);
    }

    // Checks that rectangles separated on the Y axis do not intersect.
    @Test
    public void separateVertically(){
        checkIntersection(new Rectangle(0, 11, 10, 10), false);
        checkIntersection(new Rectangle(0, -11, 10, 10), false);
    }

    // Checks that contact at either X boundary counts as intersection.
    @Test
    public void horizontalEdge(){
        checkIntersection(new Rectangle(10, 0, 10, 10), true);
        checkIntersection(new Rectangle(-10, 0, 10, 10), true);
    }

    // Checks that contact at either Y boundary counts as intersection.
    @Test
    public void verticalEdge(){
        checkIntersection(new Rectangle(0, 10, 10, 10), true);
        checkIntersection(new Rectangle(0, -10, 10, 10), true);
    }

    // Checks that rectangles touching at a corner intersect in both directions.
    @Test
    public void corner(){
        checkIntersection(new Rectangle(10, 10, 10, 10), true);
        checkIntersection(new Rectangle(-10, -10, 10, 10), true);
    }

    // Checks overlap and separation when coordinates are negative.
    @Test
    public void negativeCoordinates(){
        box0 = new Rectangle(-10, -10, 8, 8);
        checkIntersection(new Rectangle(-5, -5, 8, 8), true);
        checkIntersection(new Rectangle(-1, -5, 8, 8), false);
    }

    // Checks that the string shows the rectangle's position and dimensions.
    @Test
    public void stringConversion(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.toString(), is("<-3, 5, 7, 9>"));
    }

    private void checkIntersection(Rectangle box1, boolean expected){
        assertThat("box0 intersects box1", box0.intersects(box1), is(expected));
        assertThat("box1 intersects box0", box1.intersects(box0), is(expected));
    }
}
